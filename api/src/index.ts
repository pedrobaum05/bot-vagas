import express, { Request, Response } from "express";

const app = express();
const PORT = 3000;

// Acessando o endereço /, automaticamente vai receber uma mensagemf
app.get("/", (req: Request, res: Response) => {
    res.send("Olá! A API do bot de vagas está on. ")
});

// Só vai receber/aceitar os pedidos que vierem só desse endereço
app.listen(PORT, "127.0.0.1", () => {
    console.log(`API rodando em http://127.0.0.1:${PORT}`);
});