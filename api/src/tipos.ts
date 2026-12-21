// Molda a vaga , como se fosse igual está na tabela de vagas no banco de dados
export interface Vaga {
    readonly id: number;
    readonly fonte: string;
    readonly id_externo: string;
    titulo: string | null;
    link: string | null;
    nivel: string | null;
    tipo: string | null;
    pais: string | null;
    enviada: number;
}

//Pacote de resposta da API - Conteúdo 
export interface Resposta<T> {
    dados: T[];
    total: number;
}

export type Nivel = 
 | "junior"
 | "pleno"
 | "senior"
 | "especialista"
 | "estagio"
 | "desconhecido";

 // Verifica os dados via lista que vao ser permitidos para passar na URL
export const NIVEIS_PERMITIDOS: Nivel[] = [
    "junior",
    "pleno",
    "senior",
    "especialista",
    "estagio",
    "desconhecido",
];