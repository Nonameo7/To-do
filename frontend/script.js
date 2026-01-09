const API_URL = "http://127.0.0.1:1234";

const todoList = document.getElementById("todoList");
const doneList = document.getElementById("doneList");
const totalEl = document.getElementById("total");
const doneEl = document.getElementById("done");

document.getElementById("themeToggle").onclick = () =>
    document.body.classList.toggle("light");
async function loadTasks() {
    todoList.innerHTML = "";
    doneList.innerHTML = "";

    const res = await fetch(`${API_URL}/task/get_tasks`);
    const data = await res.json();
    const tasks = data.data || [];

    totalEl.textContent = `Total: ${tasks.length}`;
    doneEl.textContent = `Done: ${tasks.filter(t => t.is_done).length}`;

    tasks.forEach(task => {
        const li = document.createElement("li");
        li.className = `task ${task.priority}`;

        li.innerHTML = `
            <strong>${task.title}</strong><br>
            <small>${task.description || ""}</small><br>
            <button type="button" onclick="toggleDone(${task.id}, ${task.is_done})">✔</button>
            <button type="button" onclick="removeTask(${task.id})">🗑</button>
        `;

        task.is_done ? doneList.appendChild(li) : todoList.appendChild(li);
    });
}


async function addTask() {
    const title = document.getElementById("title").value.trim();
    const description = document.getElementById("description").value.trim();
    const priority = document.getElementById("priority").value;

    if (!title) return;

    await fetch(`${API_URL}/task/add_task`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, description, priority })
    });

    document.getElementById("title").value = "";
    document.getElementById("description").value = "";

    loadTasks();
}

async function toggleDone(id, isDone) {
    await fetch(
        `${API_URL}/task/${isDone ? "mark_undone" : "mark_done"}?task_id=${id}`,
        { method: "POST" }
    );
    loadTasks();
}

async function removeTask(id) {
    await fetch(`${API_URL}/task/delete_task?task_id=${id}`, {
        method: "DELETE"
    });
    loadTasks();
}

document.getElementById("addTaskBtn").onclick = addTask;
loadTasks();
