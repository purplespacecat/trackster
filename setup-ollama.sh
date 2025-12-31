#!/bin/bash
# Setup script for Ollama with llama3.2 model

set -e

echo "========================================="
echo "Trackster Ollama Setup Script"
echo "========================================="
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker is not running. Please start Docker first."
    exit 1
fi

echo "✓ Docker is running"
echo ""

# Check if ollama container exists
if docker ps -a --format '{{.Names}}' | grep -q '^trackster-ollama$'; then
    echo "⚠️  Ollama container already exists"

    # Check if it's running
    if docker ps --format '{{.Names}}' | grep -q '^trackster-ollama$'; then
        echo "✓ Ollama container is already running"
    else
        echo "Starting existing Ollama container..."
        docker start trackster-ollama
        sleep 5
        echo "✓ Ollama container started"
    fi
else
    echo "Creating and starting Ollama container..."
    docker run -d \
        --name trackster-ollama \
        -v ollama-data:/root/.ollama \
        -p 11434:11434 \
        ollama/ollama:latest

    sleep 10
    echo "✓ Ollama container created and started"
fi

echo ""
echo "Pulling llama3.2 model (this may take a few minutes)..."
docker exec trackster-ollama ollama pull llama3.2

echo ""
echo "✓ llama3.2 model pulled successfully"
echo ""

# Verify the model
echo "Verifying model..."
docker exec trackster-ollama ollama list

echo ""
echo "Testing model with a simple prompt..."
docker exec trackster-ollama ollama run llama3.2 "Say 'Hello from Ollama!'" --verbose false

echo ""
echo "========================================="
echo "✓ Ollama setup complete!"
echo "========================================="
echo ""
echo "Ollama is now running at: http://localhost:11434"
echo "Model: llama3.2"
echo ""
echo "To use Ollama in Trackster:"
echo "  1. Set LLM_PROVIDER=ollama in your .env file"
echo "  2. Restart the Trackster API"
echo ""
echo "To stop Ollama: docker stop trackster-ollama"
echo "To start Ollama: docker start trackster-ollama"
echo ""
