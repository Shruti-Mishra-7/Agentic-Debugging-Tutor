
import * as vscode from 'vscode';
import * as https from 'https';

const API_URL = 'https://agentic-debugging-tutor.onrender.com/debug';

interface DebugResponse {
    error_type: string;
    root_cause: string;
    concept: string;
    hint_1: string;
    hint_2: string;
    hint_3: string;
    fix_explanation: string;
    fixed_code: string;
}

// Remove terminal control sequences.
function cleanTerminalOutput(output: string): string {
    return output
        .replace(/\x1B\][\s\S]*?(?:\x07|\x1B\\)/g, '')
        .replace(/\x1B\[[0-?]*[ -/]*[@-~]/g, '')
        .replace(/\r/g, '')
        .trim();
}

// Extract code from an inline Python command.
function extractCode(commandLine: string): string {
    const match = commandLine.match(
        /\bpython(?:\.exe)?\s+-c\s+["']([\s\S]*?)["']\s*$/i
    );

    return match ? match[1] : commandLine;
}

// Send debugging request to FastAPI backend.
function sendDebugRequest(
    code: string,
    errorMessage: string
): Promise<DebugResponse> {

    return new Promise((resolve, reject) => {

        const requestBody = JSON.stringify({
            code: code,
            error_message: errorMessage
        });

        const request = https.request(
            API_URL,
            {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Content-Length': Buffer.byteLength(requestBody)
                }
            },
            (response) => {

                console.log('HTTP response received:', response.statusCode);

                let responseBody = '';

                response.setEncoding('utf8');

                response.on('data', (chunk: string) => {
                    responseBody += chunk;
                });

                response.on('end', () => {

                    console.log('Response body received');

                    if (
                        !response.statusCode ||
                        response.statusCode < 200 ||
                        response.statusCode >= 300
                    ) {
                        reject(
                            new Error(
                                `Backend status ${response.statusCode}: ${responseBody}`
                            )
                        );
                        return;
                    }

                    try {
                        const result =
                            JSON.parse(responseBody) as DebugResponse;

                        resolve(result);

                    } catch (error) {
                        reject(
                            new Error(
                                `JSON parsing failed: ${String(error)}`
                            )
                        );
                    }
                });

                response.on('error', (error) => {
                    reject(error);
                });
            }
        );

        // Track connection stages.
        request.on('socket', (socket) => {

            console.log('Socket assigned');

            socket.on('lookup', (error, address) => {
                console.log('DNS lookup:', error || address);
            });

            socket.on('connect', () => {
                console.log('TCP connection established');
            });

            socket.on('secureConnect', () => {
                console.log('TLS connection established');
            });

            socket.on('error', (error) => {
                console.error('Socket error:', error.message);
            });
        });

        request.on('finish', () => {
            console.log('Request body sent');
        });

        request.on('error', (error) => {
            console.error('Request error:', error.message);
            reject(error);
        });

        // Stop the request if it takes too long.
        request.setTimeout(30000, () => {
            console.error('Request timed out');

            request.destroy(
                new Error('HTTPS request timed out')
            );
        });

        request.write(requestBody);
        request.end();

        console.log('HTTPS request dispatched');
    });
}

export function activate(context: vscode.ExtensionContext) {

    console.log('Agentic Debugging Tutor is now active!');

    // Create Output panel.
    const outputChannel =
        vscode.window.createOutputChannel('Agentic Debugging Tutor');

    context.subscriptions.push(outputChannel);

    // Register extension command.
    const disposable = vscode.commands.registerCommand(
        'agentic-debugging-tutor.start',
        () => {
            vscode.window.showInformationMessage(
                'Agentic Debugging Tutor is ready!'
            );
        }
    );

    context.subscriptions.push(disposable);

    // Listen for terminal command execution.
    const terminalListener =
        vscode.window.onDidStartTerminalShellExecution(async (event) => {

            const commandLine = event.execution.commandLine.value;

            console.log(`Command started: ${commandLine}`);

            const stream = event.execution.read();
            let fullOutput = '';

            for await (const data of stream) {
                fullOutput += data;
            }

            const cleanedOutput = cleanTerminalOutput(fullOutput);

            console.log(`Captured output:\n${cleanedOutput}`);

            // Detect Python errors.
            const isPythonError =
                cleanedOutput.includes('Traceback (most recent call last):') ||
                /\b(?:Error|Exception)\s*:/.test(cleanedOutput);

            if (!isPythonError) {
                return;
            }

            const code = extractCode(commandLine);

            outputChannel.clear();
            outputChannel.appendLine('Analyzing your error...');
            outputChannel.show(true);

            console.log('Sending request to backend...');

            try {

                console.log('Starting HTTPS request...');

                const result = await sendDebugRequest(
                    code,
                    cleanedOutput
                );

                console.log('Backend response received successfully');

                // Display debugging analysis.
                outputChannel.clear();

                outputChannel.appendLine('AGENTIC DEBUGGING TUTOR');
                outputChannel.appendLine('======================');
                outputChannel.appendLine('');

                outputChannel.appendLine(`Error: ${result.error_type}`);
                outputChannel.appendLine('');

                outputChannel.appendLine(`Root Cause: ${result.root_cause}`);
                outputChannel.appendLine('');

                outputChannel.appendLine(`Concept: ${result.concept}`);
                outputChannel.appendLine('');

                outputChannel.appendLine('Hints:');
                outputChannel.appendLine(`1. ${result.hint_1}`);
                outputChannel.appendLine(`2. ${result.hint_2}`);
                outputChannel.appendLine(`3. ${result.hint_3}`);
                outputChannel.appendLine('');

                outputChannel.appendLine(
                    `Fix Explanation: ${result.fix_explanation}`
                );

                outputChannel.appendLine('');
                outputChannel.appendLine('Suggested Fixed Code:');
                outputChannel.appendLine(result.fixed_code);

                outputChannel.show(true);

            } catch (error) {

                const message = error instanceof Error
                    ? error.message
                    : String(error);

                console.error('Backend request failed:', error);

                outputChannel.appendLine('');
                outputChannel.appendLine(`API Error: ${message}`);

                outputChannel.show(true);

                vscode.window.showErrorMessage(
                    `Debugging Tutor: ${message}`
                );
            }
        });

    context.subscriptions.push(terminalListener);
}

export function deactivate() {}
