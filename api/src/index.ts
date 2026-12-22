import express, { Request, Response } from "express";
import { listarVagas } from "./banco";
import { Nivel, NIVEIS_PERMITIDOS, Resposta, Vaga } from "./tipos";
import { exigirChave } from "./seguranca"; 

const app = express();
const PORT = 3000;

// Acessando o endereço / automaticamente vai receber uma mensagem
app.get("/", (req: Request, res: Response) => {
    res.send("Olá! API do bot de vagas está on. ")
});

function ehNivelValido(valor: unknown): valor is Nivel {
    return typeof valor === "string" && (NIVEIS_PERMITIDOS as string[]).includes(valor);
}

//Vai acessar as vagas do banco e vai devolver no formato JSON
app.get("/vagas", exigirChave, (req: Request, res: Response) => {
    const nivelPedido = req.query.nivel;

    // Aparecer 'nivel', só vai passar se estiver permitida na lista
    if (nivelPedido !== undefined && !ehNivelValido(nivelPedido)) {
        res.status(400).json({ erro: "Nível inválido.", permitidos: NIVEIS_PERMITIDOS });
        return;
    }

    try {
        const vagas = listarVagas(nivelPedido);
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