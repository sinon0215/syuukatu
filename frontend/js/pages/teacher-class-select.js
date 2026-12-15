const API_BASE_URL = "";
const classListElement = document.getElementById("class-list");
const messageArea = document.getElementById("message-area");

async function apiRequest(url, options = {}) {
  const response = await fetch(`${API_BASE_URL}${url}`, { credentials: "include", ...options, headers: { "Content-Type": "application/json", ...(options.headers || {}) } });
  const result = await response.json().catch(() => ({}));
  if (response.status === 401) { location.href = "/"; throw new Error("ログインしてください"); }
  if (!response.ok || result.success === false) throw new Error(result.message || "通信に失敗しました");
  return result.data;
}
function showMessage(message, type = "danger") { messageArea.className = `alert alert-${type}`; messageArea.textContent = message; }
function renderClasses(classes) {
  document.getElementById("class-count").textContent = `${classes.length} クラス`;
  if (!classes.length) {
    classListElement.innerHTML = '<div class="loading-card">現在、担当クラスは登録されていません。</div>';
    return;
  }
  classListElement.innerHTML = classes.map((schoolClass) => `
    <button class="class-card" type="button" data-class-id="${Number(schoolClass.id)}">
      <div class="class-card-top"><span class="class-symbol"><i class="bi bi-people-fill"></i></span><span class="class-year">${Number(schoolClass.school_year)}年度</span></div>
      <h3 class="class-name">${escapeHtml(schoolClass.class_name)}</h3>
      <p class="class-meta">担当クラス</p>
      <div class="class-card-bottom"><span>ダッシュボードを開く</span><i class="bi bi-arrow-right"></i></div>
    </button>`).join("");
  classListElement.querySelectorAll("[data-class-id]").forEach((button) => button.addEventListener("click", () => {
    location.href = `/teacher/dashboard?class_id=${button.dataset.classId}`;
  }));
}
function escapeHtml(value) { return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[char])); }
async function initializePage() {
  try {
    const user = await apiRequest("/api/auth/me");
    if (user.role !== "teacher") { location.href = "/"; return; }
    document.getElementById("teacher-name").textContent = user.full_name || "教員";
    const classes = await apiRequest("/api/teacher/classes");
    renderClasses(classes);
  } catch (error) { showMessage(error.message); classListElement.innerHTML = ""; }
}
document.getElementById("logout-button").addEventListener("click", async () => {
  try { await apiRequest("/api/auth/logout", { method: "POST" }); location.href = "/"; }
  catch (error) { showMessage(error.message); }
});
initializePage();