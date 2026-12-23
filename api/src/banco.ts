import { DatabaseSync } from "node:sqlite";
import path from "node:path";
import { Nivel, Vaga } from "./tipos";

// Caminho do banco
const CAMINHO_DO_BANCO = path.join(__dirname, "..", "..", "vagas.db");

export function listarVagas(nivel?: Nivel): Vaga[] {
    // readOnly e responsavel so de ler a API - Não mexe no banco
    const banco = new DatabaseSync(CAMINHO_DO_BANCO, { readOnly: true});
    try {
        if (nivel) {
            //Envia um texto separado utilizando ? 
            const consulta = banco.prepare(
                "SELECT * FROM vagas WHERE nivel = ? ORDER BY id DESC"
            );
            return consulta.all(nivel) as unknown as Vaga[];
        }
        const consulta = banco.prepare("SELECT * FROM vagas ORDER BY id DESC");
        return consulta.all() as unknown as Vaga[];
    } finally {
        banco.close(); // Banco fecha mesmo se der erro
    }
}