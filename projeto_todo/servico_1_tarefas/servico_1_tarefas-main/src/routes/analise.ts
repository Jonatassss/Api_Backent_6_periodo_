import { Router } from 'express'
import { requireAuth } from '../middlewares/auth'
import { integrationService } from '../services/integrationService'
import { asyncHandler } from '../utils/asyncHandler'

const router = Router()

router.use(requireAuth)

router.get('/resumo', asyncHandler(async (req: any, res) => {
  const resumo = await integrationService.obterResumo(req.user.id)

  return res.json({
    success: true,
    data: resumo
  })
}))

export default router