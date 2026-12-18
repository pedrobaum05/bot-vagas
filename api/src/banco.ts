import { DatabaseSync } from "node:sqlite";
import path from "node:path";
import { Vaga } from "./tipos";

// Caminho do banco
const CAMINHO_DO_BANCO = path.join(__dirname, "..", "..", "vagas.db");

export function listarVagas(): Vaga[] {
    // readOnly e responsavel so de ler a API - Não mexe no banco
    const banco = new DatabaseSync(CAMINHO_DO_BANCO, { readOnly: true});
    try {
        const consulta = banco.prepare("SELECT * FROM vagas ORDER BY id DESC");
        return consulta.all() as unknown as Vaga[];
    } finally {
        banco.close();
    }
}