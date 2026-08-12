package com.example.client;

import org.java_websocket.WebSocket;
import org.java_websocket.handshake.ClientHandshake;
import org.java_websocket.server.WebSocketServer;

import java.net.InetSocketAddress;

public class CoordinateWebSocketServer extends WebSocketServer {

    public CoordinateWebSocketServer(int port) {
        super(new InetSocketAddress(port));
    }

    @Override
    public void onOpen(WebSocket connection, ClientHandshake handshake) {
        System.out.println("[CoordinateBridge] Python connected!");
    }

    public void sendCoordinates(double x, double y, double z) {
        String message = String.format(
            "{\"x\":%.6f,\"y\":%.6f,\"z\":%.6f}",
            x, y, z
        );

        broadcast(message);
    }

    @Override
    public void onClose(WebSocket connection, int code,
                        String reason, boolean remote) {
        System.out.println("[CoordinateBridge] Python disconnected.");
    }

    @Override
    public void onMessage(WebSocket connection, String message) {
        // Python sent us something.
    }

    @Override
    public void onError(WebSocket connection, Exception exception) {
        System.err.println("[CoordinateBridge] WebSocket error:");
        exception.printStackTrace();
    }

    @Override
    public void onStart() {
        System.out.println("[CoordinateBridge] WebSocket server started.");
    }
}