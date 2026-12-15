const API_BASE_URL = "";
const queryParams = new URLSearchParams(location.search);
const classId = Number(queryParams.get("class_id"));
const messageArea = document.getElementById("message-area");
let studentModal;
let currentStudents = [];

async function apiRequest(url, options = {}) {
  const response = await fetch(`${API_BASE_URL}${url}`, { credentials: "include", ...options, headers: { "Content-Type": "application/json", ...(options.headers || {}) } });
  const result = await response.json().catch(() => ({}));
  if (response.status === 401) { location.href = "/"; throw new Error("ログインしてください"); }
  if (!response.ok || result.success === false) throw new Error(result.message || "通信に失敗しました");
  return result.data;
}
function escapeHtml(value) { return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[char])); }
function showMessage(message, type = "danger") { messageArea.className = `alert alert-${type}`; messageArea.textContent = message; }
function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? String(value).slice(0,10) : new Intl.DateTimeFormat("ja-JP",{year:"numeric",month:"2-digit",day:"2-digit"}).format(date);
}
function statusLabel(status) {
  const labels = {considering:"検討中",document_screening:"書類選考",first_interview:"一次面接",second_interview:"二次面接",final_interview:"最終面接",offered:"内定",rejected:"不採用",withdrawn:"辞退"};
  return labels[status] || status || "未設定";
}
function renderSummary(data) {
  const summary = data.summary || {};
  document.getElementById("class-title").textContent = data.class?.class_name || "クラスダッシュボード";
  document.getElementById("class-subtitle").textContent = `${data.class?.school_year || ""}年度の就職活動状況`;
  document.getElementById("kpi-students").textContent = summary.student_count ?? 0;
  document.getElementById("kpi-active").textContent = summary.active_students ?? 0;
  document.getElementById("kpi-applications").textContent = summary.total_applications ?? 0;
  document.getElementById("kpi-offer-rate").textContent = summary.offer_rate ?? 0;
  document.getElementById("kpi-follow-up").textContent = summary.follow_up_count ?? 0;
}
function renderFollowUps(items) {
  document.getElementById("follow-count").textContent = `${items.length}名`;
  if (!items.length) { document.getElementById("follow-list").innerHTML = '<p class="empty-state">現在、要フォローの学生はいません。</p>'; return; }
  document.getElementById("follow-list").innerHTML = items.slice(0,8).map(item => `
    <div class="follow-item"><div><div class="follow-name">${escapeHtml(item.full_name)}</div><div class="follow-reason">${(item.follow_up_reasons || []).map(escapeHtml).join(" / ")}</div></div><button class="text-action" data-open-student="${Number(item.student_id)}">詳細 <i class="bi bi-arrow-right"></i></button></div>`).join("");
  bindStudentButtons();
}
function renderSchedule(items) {
  if (!items.length) { document.getElementById("schedule-list").innerHTML = '<p class="empty-state">今後7日間の選考予定はありません。</p>'; return; }
  document.getElementById("schedule-list").innerHTML = items.slice(0,8).map(item => {
    const date = item.scheduled_at ? new Date(item.scheduled_at) : null;
    const day = date && !Number.isNaN(date.getTime()) ? date.getDate() : "—";
    const month = date && !Number.isNaN(date.getTime()) ? `${date.getMonth()+1}月` : "";
    const time = date && !Number.isNaN(date.getTime()) ? new Intl.DateTimeFormat("ja-JP",{hour:"2-digit",minute:"2-digit"}).format(date) : "";
    return `<div class="schedule-item"><div class="schedule-date">${month}<strong>${day}</strong></div><div><div class="schedule-title">${escapeHtml(item.title || item.event_type_label || "選考予定")}</div><div class="schedule-meta">${escapeHtml(item.student_name)} ・ ${escapeHtml(item.company_name)} ・ ${time}</div></div></div>`;
  }).join("");
}
function renderStudents(items, total) {
  currentStudents = items;
  document.getElementById("student-total").textContent = `${total}名`;
  const tbody = document.getElementById("student-table-body");
  if (!items.length) { tbody.innerHTML = '<tr><td colspan="6" class="text-center py-4 text-muted">該当する学生はいません。</td></tr>'; return; }
  tbody.innerHTML = items.map(item => {
    const statusClass = item.needs_follow_up ? "danger" : (Number(item.inactive_days) >= 14 ? "warning" : "");
    const statusText = item.needs_follow_up ? "要フォロー" : (Number(item.inactive_days) >= 14 ? "更新なし" : "活動中");
    return `<tr><td><div class="student-name">${escapeHtml(item.full_name)}</div><div class="student-id">${escapeHtml(item.login_id)}</div></td><td>${item.application_count ?? 0}社</td><td>${item.offered_count ?? 0}社</td><td>${formatDate(item.last_activity_at)}</td><td><span class="status-chip ${statusClass}">${statusText}</span></td><td><button class="student-open" data-open-student="${Number(item.student_id)}">詳細を見る</button></td></tr>`;
  }).join("");
  bindStudentButtons();
}
function bindStudentButtons() {
  document.querySelectorAll("[data-open-student]").forEach(button => {
    if (button.dataset.bound) return;
    button.dataset.bound = "1";
    button.addEventListener("click", () => openStudentDetail(Number(button.dataset.openStudent)));
  });
}
async function fetchStudents() {
  const keyword = document.getElementById("student-search").value.trim();
  const activityStatus = document.getElementById("student-filter").value;
  const params = new URLSearchParams({activity_status:activityStatus,sort_by:"name",sort_order:"asc",limit:"100"});
  if (keyword) params.set("keyword",keyword);
  const result = await apiRequest(`/api/teacher/classes/${classId}/students?${params}`);
  renderStudents(result.items || [], result.total || 0);
}
async function openStudentDetail(studentId) {
  const modalElement = document.getElementById("student-detail-modal");
  studentModal ||= new bootstrap.Modal(modalElement);
  document.getElementById("detail-content").innerHTML = '<p class="text-muted">学生情報を読み込んでいます...</p>';
  studentModal.show();
  try {
    const [detail, guidance] = await Promise.all([
      apiRequest(`/api/teacher/students/${studentId}`),
      apiRequest(`/api/teacher/students/${studentId}/guidance-records`).catch(() => [])
    ]);
    const student = detail.student || {};
    document.getElementById("detail-title").textContent = student.full_name || "学生詳細";
    document.getElementById("detail-subtitle").textContent = `ログインID：${student.login_id || "—"}`;
    const applications = detail.applications || [];
    const appHtml = applications.length ? applications.map(app => `
      <article class="detail-app"><h4>${escapeHtml(app.company_name)} <span class="status-chip">${escapeHtml(statusLabel(app.status))}</span></h4>
      <p>職種：${escapeHtml(app.position_name || "未設定")}　/　応募日：${formatDate(app.applied_at)}</p>
      ${app.notes ? `<p>メモ：${escapeHtml(app.notes)}</p>` : ""}
      ${(app.events || []).map(event => `<div class="detail-event"><strong>${escapeHtml(event.title || event.event_type)}</strong> ・ ${formatDate(event.scheduled_at)} ・ ${escapeHtml(event.status)}</div>`).join("")}
      ${(app.memos || []).map(memo => `<div class="detail-memo"><strong>選考メモ</strong><br>${escapeHtml(memo.memo_content || "")}${memo.reflection ? `<br><strong>振り返り：</strong>${escapeHtml(memo.reflection)}` : ""}${memo.next_action ? `<br><strong>次の行動：</strong>${escapeHtml(memo.next_action)}` : ""}</div>`).join("")}
      </article>`).join("") : '<p class="text-muted small">応募企業はまだ登録されていません。</p>';
    const guidanceHtml = Array.isArray(guidance) && guidance.length ? guidance.map(record => `<div class="detail-memo mb-2"><strong>${formatDate(record.created_at)}</strong><br>${escapeHtml(record.content || record.note_text || record.guidance_content || "指導記録")}</div>`).join("") : '<p class="text-muted small">指導記録はありません。</p>';
    document.getElementById("detail-content").innerHTML = `<section class="detail-section"><h3>応募・選考状況（${applications.length}件）</h3>${appHtml}</section><section class="detail-section"><h3>教員指導記録</h3>${guidanceHtml}</section>`;
  } catch (error) { document.getElementById("detail-content").innerHTML = `<div class="alert alert-danger">${escapeHtml(error.message)}</div>`; }
}
async function initializePage() {
  if (!Number.isInteger(classId) || classId <= 0) { location.href = "/teacher/class-select"; return; }
  try {
    const user = await apiRequest("/api/auth/me");
    if (user.role !== "teacher") { location.href = "/"; return; }
    document.getElementById("teacher-name").textContent = user.full_name || "教員";
    const [summary, followUps, schedule] = await Promise.all([
      apiRequest(`/api/teacher/dashboard?class_id=${classId}`),
      apiRequest(`/api/teacher/classes/${classId}/follow-ups`),
      apiRequest(`/api/teacher/classes/${classId}/schedule`)
    ]);
    renderSummary(summary);
    renderFollowUps(followUps.items || []);
    renderSchedule(schedule || []);
    await fetchStudents();
    document.getElementById("updated-label").textContent = `最終取得：${new Intl.DateTimeFormat("ja-JP",{hour:"2-digit",minute:"2-digit"}).format(new Date())}`;
  } catch (error) { showMessage(error.message); }
}
document.getElementById("search-button").addEventListener("click", () => fetchStudents().catch(error => showMessage(error.message)));
document.getElementById("student-search").addEventListener("keydown", event => { if (event.key === "Enter") fetchStudents().catch(error => showMessage(error.message)); });
document.getElementById("student-filter").addEventListener("change", () => fetchStudents().catch(error => showMessage(error.message)));
document.getElementById("logout-button").addEventListener("click", async () => {
  try { await apiRequest("/api/auth/logout",{method:"POST"}); location.href="/"; }
  catch (error) { showMessage(error.message); }
});
initializePage();