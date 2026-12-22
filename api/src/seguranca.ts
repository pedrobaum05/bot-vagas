import { timingSafeEqual } from "node:crypto";
import path from "node:path";
import { NextFunction, Request, Response } from "express";

try {
    process.loadEnvFile(path.join(__dirname, "..", ".env"));
} catch {

}

const CHAVE = process.env.API_KEY;

if (!CHAVE) {
    throw new Error("API_KEY não definida, verificar os arquivos");
}

function chaveConfere(enviada: string): boolean {
    const a = Buffer.from(enviada);
    const b = Buffer.from(CHAVE as string);
    return a.length === b.length && timingSafeEqual(a, b);
}

// Verifica se a chave está configurada/Como se fosse um porteiro
export function exigirChave(req: Request, res: Response, next: NextFunction): void {
    const enviada = req.header("x-api-key");

    if (!enviada || !chaveConfere(enviada)) {
        res.status(401).json({ erro: "Chave ausente ou inválida" });
        return;
    }

    next();
}