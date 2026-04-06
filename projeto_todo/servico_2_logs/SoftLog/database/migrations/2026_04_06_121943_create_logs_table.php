<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::create('logs', function (Blueprint $table) {   // tabela do que foi pedido.
    $table->id();
    $table->string('acao');
    $table->text('detalhe')->nullable();
    $table->unsignedBigInteger('usuarioId')->nullable();
    $table->timestamps();
});
            
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('logs');
    }
};
