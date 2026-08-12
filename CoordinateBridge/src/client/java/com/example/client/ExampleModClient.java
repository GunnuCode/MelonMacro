package com.example.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;

public class ExampleModClient implements ClientModInitializer {

    private CoordinateWebSocketServer server;

    private static final long SEND_INTERVAL_MS = 50;
    private long lastSendTime = 0;

    @Override
    public void onInitializeClient() {
        server = new CoordinateWebSocketServer(8765);
        server.start();

        System.out.println(
            "[CoordinateBridge] WebSocket server started on port 8765"
        );

        ClientTickEvents.END_CLIENT_TICK.register(client -> {

            if (client.player == null) {
                return;
            }

            long currentTime = System.currentTimeMillis();

            if (currentTime - lastSendTime >= SEND_INTERVAL_MS) {

                double x = client.player.getX();
                double y = client.player.getY();
                double z = client.player.getZ();

                server.sendCoordinates(x, y, z);

                lastSendTime = currentTime;
            }
        });
    }
}