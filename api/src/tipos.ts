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