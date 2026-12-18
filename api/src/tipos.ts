// Molda a vaga , como se fosse igual está na tabela de vagas no banco de dados
export interface Vaga {
    id: number;
    fonte: string;
    id_externo: string;
    titulo: string | null;
    link: string | null;
    nivel: string | null;
    tipo: string | null;
    pais: string | null;
    enviada: number;
}