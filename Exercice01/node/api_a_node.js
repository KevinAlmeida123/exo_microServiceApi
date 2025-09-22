const express = require('express');
const axios = require('axios');
const app = express();
const port = 9001;

app.use(express.json());

const API_B_URL = "http://localhost:9002/stepB";

app.post('/stepA', async (req, res) => {
    try {
        const { message, trace = [] } = req.body;

        const upperMessage = message.toUpperCase();

        const updatedTrace = [...trace];
        updatedTrace.push({
            service: "service-a",
            language: "JavaScript",
            info: { "action": "uppercase" },
            timestamp: new Date().toISOString()
        });

        const response = await axios.post(API_B_URL, {
            message: upperMessage,
            trace: updatedTrace
        });

        res.json(response.data);

    } catch (error) {
        res.status(500).json({
            error: "Erreur API A",
            details: error.message
        });
    }
});

app.listen(port, () => {
    console.log(`API A démarrée sur le port ${port}`);
});