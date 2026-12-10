let turma = [];



function lerCampos() {
  return {
    nome: document.getElementById("nome").value.trim(),
    idade: document.getElementById("idade").value.trim(),
    materia: document.getElementById("materia").value.trim()
  };
}

function preencherCampos(aluno) {
  document.getElementById("nome").value = aluno.nome;
  document.getElementById("idade").value = aluno.idade;
  document.getElementById("materia").value = aluno.materia_preferida;
}

function limparCampos() {
  document.getElementById("nome").value = "";
  document.getElementById("idade").value = "";
  document.getElementById("materia").value = "";
  document.getElementById("nome").focus();
}

function mostrarMensagem(texto) {
  const p = document.getElementById("mensagem");
  p.textContent = texto;
  if (texto.startsWith("[OK]")) {
    p.className = "mensagem ok";
  } else if (texto.startsWith("[AVISO]")) {
    p.className = "mensagem aviso";
  } else {
    p.className = "mensagem erro";
  }
}


function buscar(nome) {
  for (const aluno of turma) {
    if (aluno.nome.toLowerCase() === nome.toLowerCase()) {
      return aluno;
    }
  }
  return null;
}

function idadeValida(idade) {
  return /^[0-9]+$/.test(idade);
}



function cadastrar() {
  const dados = lerCampos();     

  
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno.");
    return;
  }
  if (buscar(dados.nome) !== null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " já está cadastrado.");
    return;
  }
  if (!idadeValida(dados.idade)) {
    mostrarMensagem("[ERRO] A idade precisa ser um número inteiro.");
    return;
  }

 
  let aluno = {
    nome: dados.nome,
    idade: Number(dados.idade),
    materia_preferida: dados.materia
  };

  
  turma.push(aluno);

  mostrarMensagem("[OK] O aluno " + dados.nome + " foi cadastrado.");
  limparCampos();
  listar();
}


function consultar() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno para consultar.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  preencherCampos(aluno);
  mostrarMensagem("[OK] Nome: " + aluno.nome +
                  " | Idade: " + aluno.idade +
                  " | Matéria preferida: " + aluno.materia_preferida);
}


function atualizar() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno que será atualizado.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  if (dados.idade !== "" && !idadeValida(dados.idade)) {
    mostrarMensagem("[ERRO] A idade precisa ser um número inteiro.");
    return;
  }

  let alteracoes = [];         

  if (dados.idade !== "" && Number(dados.idade) !== aluno.idade) {
    alteracoes.push("idade de " + aluno.idade + " para " + dados.idade);
    aluno.idade = Number(dados.idade);          
  }
  if (dados.materia !== "" && dados.materia !== aluno.materia_preferida) {
    alteracoes.push("matéria de " + aluno.materia_preferida + " para " + dados.materia);
    aluno.materia_preferida = dados.materia;
  }

  if (alteracoes.length === 0) {
    mostrarMensagem("[AVISO] Nenhum dado de " + aluno.nome + " foi alterado.");
  } else {
    mostrarMensagem("[OK] " + aluno.nome + ": " + alteracoes.join(", ") + ".");
    listar();
  }
}

function excluir() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno para excluir.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  if (!confirm("Deseja mesmo excluir o aluno " + aluno.nome + "?")) {
    mostrarMensagem("[AVISO] Exclusão cancelada.");
    return;
  }
  const posicao = turma.indexOf(aluno);  
  turma.splice(posicao, 1);               
  mostrarMensagem("[OK] O aluno " + aluno.nome + " foi excluído.");
  limparCampos();
  listar();
}

function listar() {
  const tabela = document.getElementById("tabela");
  tabela.innerHTML = "";

  for (const aluno of turma) {
    const linha = document.createElement("tr");
    linha.innerHTML =
      "<td>" + aluno.nome + "</td>" +
      "<td>" + aluno.idade + "</td>" +
      "<td>" + aluno.materia_preferida + "</td>";
    linha.onclick = function () {      
      preencherCampos(aluno);
    };
    tabela.appendChild(linha);
  }

  if (turma.length === 0) {
    tabela.innerHTML = "<tr><td colspan='3' class='vazio'>A turma está vazia.</td></tr>";
  }
  document.getElementById("total").textContent = "Total de alunos: " + turma.length;
}


listar();