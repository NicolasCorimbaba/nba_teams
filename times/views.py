import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Time


def time_para_dict(time):
    return {
        "id": time.id,
        "nome": time.nome,
        "sigla": time.sigla,
        "cidade": time.cidade,
        "conferencia": time.conferencia,
        "titulos": time.titulos,
        "ano_fundacao": time.ano_fundacao,
        "arena": time.arena,
    }


def validar_dados(dados):
    if not isinstance(dados, dict):
        return "Os dados devem ser um objeto JSON."

    campos_texto = {
        "nome": 100,
        "sigla": 3,
        "cidade": 100,
        "conferencia": 10,
        "arena": 100
    }

    for campo, limite in campos_texto.items():
        valor = dados.get(campo)

        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} é obrigatório e deve ser um texto."

        if len(valor) > limite:
            return f"O campo {campo} deve ter até {limite} caracteres."

    for campo in ["titulos", "ano_fundacao"]:
        if type(dados.get(campo)) is not int:
            return f"O campo {campo} deve ser um número inteiro."

    if dados["titulos"] < 0:
        return "A quantidade de títulos não pode ser negativa."

    if dados["ano_fundacao"] <= 0:
        return "O ano de fundação deve ser positivo."

    if dados["conferencia"] not in ["Leste", "Oeste"]:
        return "A conferência deve ser Leste ou Oeste."

    return None


@csrf_exempt
def times(request):
    if request.method == "GET":
        lista = []

        for time in Time.objects.all().order_by("nome"):
            lista.append(time_para_dict(time))

        return JsonResponse({"times": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {"erro": "JSON inválido."}, status=400
            )

        erro = validar_dados(dados)

        if erro:
            return JsonResponse({"erro": erro}, status=400)

        time = Time.objects.create(
            nome=dados["nome"],
            sigla=dados["sigla"],
            cidade=dados["cidade"],
            conferencia=dados["conferencia"],
            titulos=dados["titulos"],
            ano_fundacao=dados["ano_fundacao"],
            arena=dados["arena"],
        )

        return JsonResponse(time_para_dict(time), status=201)

    return JsonResponse(
        {"erro": "Método não permitido."}, status=405
    )


@csrf_exempt
def time_detalhe(request, id):
    try:
        time = Time.objects.get(id=id)
    except Time.DoesNotExist:
        return JsonResponse(
            {"erro": "Time não encontrado."}, status=404
        )

    if request.method == "GET":
        return JsonResponse(time_para_dict(time))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {"erro": "JSON inválido."}, status=400
            )

        if not isinstance(dados, dict):
            return JsonResponse(
                {"erro": "Os dados devem ser um objeto JSON."},
                status=400
            )

        dados_atualizados = time_para_dict(time)
        dados_atualizados.update(dados)

        erro = validar_dados(dados_atualizados)

        if erro:
            return JsonResponse({"erro": erro}, status=400)

        time.nome = dados.get("nome", time.nome)
        time.sigla = dados.get("sigla", time.sigla)
        time.cidade = dados.get("cidade", time.cidade)
        time.conferencia = dados.get("conferencia", time.conferencia)
        time.titulos = dados.get("titulos", time.titulos)
        time.ano_fundacao = dados.get("ano_fundacao", time.ano_fundacao)
        time.arena = dados.get("arena", time.arena)

        time.save()

        return JsonResponse(time_para_dict(time))

    if request.method == "DELETE":
        time.delete()
        return HttpResponse(status=204)

    return JsonResponse(
        {"erro": "Método não permitido."}, status=405
    )


def pagina(request):
    return render(request, "times/index.html")