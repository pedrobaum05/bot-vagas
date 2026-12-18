import express, { Request, Response } from "express";
import { listarVagas } from "./banco";
import { Resposta, Vaga } from "./tipos";

const app = express();
const PORT = 3000;

// Acessando o endereço / automaticamente vai receber uma mensagem
app.get("/", (req: Request, res: Response) => {
    res.send("Olá! API do bot de vagas está on. ")
});

//Vai acessar as vagas do banco e vai devolver no formato JSON
app.get("/vagas", (req: Request, res: Response) => {
    try {
        const vagas = listarVagas();
        const resposta: Resposta<Vaga> = { dados: vagas, total: vagas.length };
        res.json(resposta);
    } catch (erro) {
        console.error("Erro ao ler as vagas:", erro);
        res.status(500).json({ erro: "Não foi possível ler as vagas." });
    }
});

// Só vai receber/aceitar os pedidos que vierem só desse endereço
app.listen(PORT, "127.0.0.1", () => {
    console.log(`API rodando em http://127.0.0.1:${PORT}`);
});