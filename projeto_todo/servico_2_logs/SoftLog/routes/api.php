<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\LogController;

Route::middleware('auth:sanctum')->group(function () {
    Route::post('/logs', [LogController::class, 'store']);
    Route::get('/logs', [LogController::class, 'index']);
});