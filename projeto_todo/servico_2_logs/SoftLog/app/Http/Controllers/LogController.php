<?php

namespace App\Http\Controllers;

use App\Models\Log;
use Illuminate\Http\Request;

class LogController extends Controller
{
    /**
     * Display a listing of the resource.
     */
    public function index()
    {
        return Log::where('usuarioId', auth('sanctum')->id())->get();
    }

    /**
     * Store a newly created resource in storage.
     */
    public function store(Request $request)
    {
        $acoesPermitidas = [
            'CRIAR_TAREFA',
            'CONCLUIR_TAREFA',
            'ACESSO_NEGADO',
            'ERRO'
        ];

        if (!in_array($request->acao, $acoesPermitidas)) {
            return response()->json([
                'erro' => 'Ação inválida'
            ], 400);
        }

        $usuarioId = auth('sanctum')->id();
        if (!$usuarioId) {
            return response()->json([
                'erro' => 'Usuário não autenticado para isso'
            ], 401);
        }

        $log = Log::create([
            'acao' => $request->acao,
            'detalhe' => $request->detalhe,
            'usuarioId' => $usuarioId
        ]);

        return response()->json($log, 201);
    }
}
