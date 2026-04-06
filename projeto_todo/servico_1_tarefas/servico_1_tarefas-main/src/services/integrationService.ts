import axios from 'axios'

const LARAVEL_URL = 'http://localhost:8000/api/logs'
const FASTAPI_URL = 'http://localhost:8001/analisador'

const TOKEN = 'SEU_TOKEN_SANCTUM_AQUI'

export const integrationService = {
  async enviarLog(acao: string, detalhe: string) {
    try {
      await axios.post(
        LARAVEL_URL,
        { acao, detalhe },
        {
          headers: {
            Authorization: `Bearer ${TOKEN}`
          }
        }
      )
    } catch (error: any) {
      console.error('Erro ao enviar log:', error.message)
    }
  },

  async obterResumo(usuarioId: number) {
    try {
      const response = await axios.get(`${FASTAPI_URL}/${usuarioId}`)
      return response.data
    } catch (error: any) {
      console.error('Erro ao buscar resumo:', error.message)
      return null
    }
  }
}