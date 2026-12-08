// =========================================================================
// アプリケーション状態管理・UI描画・イベント処理
// =========================================================================
let appState = {
    role: null,
    loggedInStudentId: 1,
    selectedClassId: null,
    teacherTab: "all",
    detailStudentId: null,
    pendingDeleteAppId: null,
    offerChart: null,
    jobChart: null
};

let studentQuick = "all";

function getCurrentStudent() {
    return allStudents.find(s => s.student_id === appState.loggedInStudentId);
}

// トースト通知ヘルパー
function showToastMessage(message, type = 'primary') {
    const container = document.getElementById('ui-toast-container');
    const toastEl = document.createElement('div');
    toastEl.className = `alert alert-${type} shadow-sm py-2 px-3 mb-2 d-flex align-items-center gap-2`;
    toastEl.style.fontSize = '0.92rem';
    toastEl.innerHTML = `<i class="bi bi-info-circle-fill"></i><span>${message}</span>`;
    container.appendChild(toastEl);
    setTimeout(() => {
        toastEl.remove();
    }, 3000);
}

// =========================================================================
// [ui-status-badge] 共通バッジ・進捗バー生成ヘルパー
// =========================================================================
function togglePw(btn) {
    const input = document.getElementById('input-auth-password');
    const show = input.type === 'password';
    input.type = show ? 'text' : 'password';
    btn.innerHTML = `<i class="bi bi-eye${show ? '-slash' : ''}"></i>`;
}

function daysUntil(d) {
    if (!d) return null;
    return Math.round((new Date(d + "T00:00:00") - CURRENT_DATE) / 86400000);
}

function isActiveApp(a) {
    return !["内定", "お見送り"].includes(a.status);
}

function renderDueBadge(d) {
    const n = daysUntil(d);
    if (n === null) return '';
    if (n < 0) return '<span class="due-badge text-muted">終了</span>';
    if (n === 0) return '<span class="due-badge text-danger">今日！</span>';
    if (n <= 3) return `<span class="due-badge text-danger">あと${n}日</span>`;
    if (n <= 7) return `<span class="due-badge text-warning-emphasis">あと${n}日</span>`;
    return `<span class="due-badge text-muted">あと${n}日</span>`;
}

function renderStageBar(status) {
    if (status === "お見送り") {
        return `<div class="stage-bar out" title="お見送り">${STAGES.map((_, i) => `<i class="${i < 2 ? 'on' : ''}"></i>`).join('')}</div>`;
    }
    const idx = STAGES.indexOf(status);
    return `<div class="stage-bar ${status === '内定' ? 'done' : ''}" title="${status}">${STAGES.map((_, i) => `<i class="${i <= idx ? 'on' : ''}"></i>`).join('')}</div>`;
}

function setStudentQuick(q) {
    studentQuick = q;
    document.querySelectorAll('#ui-student-kpi .stat-chip').forEach(b => b.classList.toggle('active', b.dataset.q === q));
    renderTblStudentApps();
}

function updateStudentKpi(apps) {
    const t = (id, v) => document.getElementById(id).innerText = v;
    t('sk-total', apps.length);
    t('sk-active', apps.filter(isActiveApp).length);
    t('sk-week', apps.filter(a => { const n = daysUntil(a.next_event_date); return n !== null && n >= 0 && n <= 7; }).length);
    t('sk-offer', apps.filter(a => a.status === '内定').length);
}

function renderReminders() {
    const s = getCurrentStudent();
    const el = document.getElementById('ui-reminder-list');
    if (!s || !el) return;
    const list = s.applications
        .filter(a => { const n = daysUntil(a.next_event_date); return n !== null && n >= 0 && n <= 7; })
        .sort((a, b) => a.next_event_date.localeCompare(b.next_event_date));
    el.innerHTML = list.length
        ? list.map(a => `・<strong>${a.next_event_date}</strong>：${a.company_name}（${a.status}）${renderDueBadge(a.next_event_date)}`).join('<br>')
        : '・直近1週間の予定はありません';
}

function renderUiStatusBadge(statusText) {
    const badgeClass = STATUS_BADGE_MAP[statusText] || "bg-secondary";
    return `<span class="badge ui-status-badge ${badgeClass}">${statusText}</span>`;
}

// =========================================================================
// [layout-auth] 認証・ログイン制御（ID・パスワードによる自動ロール判別）
// =========================================================================
function fillDemoAccount(type) {
    document.getElementById('ui-auth-error').style.display = 'none';
    if (type === 'student') {
        document.getElementById('input-auth-login-id').value = "24001";
        document.getElementById('input-auth-password').value = "password123";
    } else {
        document.getElementById('input-auth-login-id').value = "t-sato@school.ac.jp";
        document.getElementById('input-auth-password').value = "teacher123";
    }
}

function handleUnifiedLogin(event) {
    event.preventDefault();
    const loginId = document.getElementById('input-auth-login-id').value.trim();
    const password = document.getElementById('input-auth-password').value;
    const errorBox = document.getElementById('ui-auth-error');
    const errorMsg = document.getElementById('ui-auth-error-msg');

    const matched = AUTH_ACCOUNTS.find(acc => acc.login_id === loginId && acc.password === password);

    if (!matched) {
        errorMsg.innerText = "ログインIDまたはパスワードが正しくありません。";
        errorBox.style.display = 'block';
        return;
    }

    errorBox.style.display = 'none';
    appState.role = matched.role;
    document.getElementById('layout-auth').style.display = 'none';
    document.getElementById('layout-app').style.display = 'flex';

    if (matched.role === 'student') {
        appState.loggedInStudentId = matched.student_id || 1;
        const student = getCurrentStudent();
        document.getElementById('ui-logged-user').innerHTML = `<i class="bi bi-person-circle me-1 text-primary"></i>${student.student_number} ${student.name}`;
        document.getElementById('ui-breadcrumb').innerText = "マイページ";

        document.getElementById('ui-student-page-title').innerText = `マイページ（学籍番号：${student.student_number} / ${student.name}）`;
        document.getElementById('ui-student-page-sub').innerText = `希望職種：${student.desired_job || '未設定'}`;

        document.getElementById('section-student-home').style.display = 'block';
        document.getElementById('section-teacher-class-select').style.display = 'none';
        document.getElementById('section-teacher-dashboard').style.display = 'none';
        renderTblStudentApps();
        renderStudentGeneralTeacherNotes();
    } else {
        document.getElementById('ui-logged-user').innerHTML = `<i class="bi bi-mortarboard-fill me-1 text-dark"></i>${matched.display_name}`;
        document.getElementById('section-student-home').style.display = 'none';
        openClassSelectView();
    }
}

function handleLogout() {
    appState.role = null;
    appState.selectedClassId = null;
    document.getElementById('layout-app').style.display = 'none';
    document.getElementById('layout-auth').style.display = 'block';
}

function handleBrandClick() {
    if (appState.role === 'teacher') openClassSelectView();
    else if (appState.role === 'student') window.scrollTo({ top: 0, behavior: 'smooth' });
}

// =========================================================================
// 生徒側：希望職種設定モーダル制御
// =========================================================================
function openDesiredJobModal() {
    const student = getCurrentStudent();
    if (!student) return;
    const currentJob = student.desired_job || "";
    const presetSelect = document.getElementById('select-desired-job-preset');
    const textInput = document.getElementById('input-desired-job-text');

    const hasPreset = Array.from(presetSelect.options).some(opt => opt.value === currentJob);
    presetSelect.value = hasPreset ? currentJob : "";
    textInput.value = currentJob;

    new bootstrap.Modal(document.getElementById('mdl-desired-job')).show();
}

function syncDesiredJobInput(selectedVal) {
    if (selectedVal) {
        document.getElementById('input-desired-job-text').value = selectedVal;
    }
}

function saveDesiredJob() {
    const student = getCurrentStudent();
    const newJob = document.getElementById('input-desired-job-text').value.trim();
    if (!newJob) {
        showToastMessage("希望職種を入力または選択してください。", "warning");
        return;
    }
    student.desired_job = newJob;
    document.getElementById('ui-student-page-sub').innerText = `希望職種：${student.desired_job}`;
    bootstrap.Modal.getInstance(document.getElementById('mdl-desired-job')).hide();
    showToastMessage(`希望職種を「${newJob}」に更新しました。`, "success");
}

// =========================================================================
// 共通ロジック：要フォロー判定（14日以上未更新）
// =========================================================================
function calcDaysSinceUpdate(dateStr) {
    const updatedDate = new Date(dateStr + "T00:00:00");
    return Math.floor((CURRENT_DATE - updatedDate) / (1000 * 60 * 60 * 24));
}

function isStudentNeedsFollowUp(student) {
    return calcDaysSinceUpdate(student.updated_at) >= FOLLOWUP_THRESHOLD_DAYS;
}

// =========================================================================
// 教員画面①：クラス選択（クラス名・学科名検索対応）
// =========================================================================
function normalizeSearchText(str) {
    return (str || "")
        .toLowerCase()
        .replace(/[Ａ-Ｚａ-ｚ０-９]/g, s => String.fromCharCode(s.charCodeAt(0) - 0xFEE0))
        .replace(/\s+/g, "");
}

function resetTeacherClassSearch() {
    document.getElementById('input-search-teacher-class').value = "";
    renderClassSelectCards();
}

function openClassSelectView() {
    appState.selectedClassId = null;
    document.getElementById('ui-breadcrumb').innerText = "担当クラス選択";
    document.getElementById('section-teacher-dashboard').style.display = 'none';
    document.getElementById('section-teacher-class-select').style.display = 'block';
    renderClassSelectCards();
}

function renderClassSelectCards() {
    const rawQuery = document.getElementById('input-search-teacher-class').value;
    const query = normalizeSearchText(rawQuery);

    const filteredClasses = classMaster.filter(cls => {
        if (!query) return true;
        const target = normalizeSearchText(`${cls.class_name}${cls.department}${cls.class_id}${cls.teacher_name}`);
        return target.includes(query);
    });

    const container = document.getElementById('grid-teacher-classes');
    if (filteredClasses.length === 0) {
        container.innerHTML = `
            <div class="col-12">
                <div class="card p-5 text-center text-muted">
                    <i class="bi bi-search fs-2 mb-2"></i>
                    <div>「${rawQuery}」に一致するクラスが見つかりませんでした。</div>
                </div>
            </div>
        `;
        return;
    }

    container.innerHTML = filteredClasses.map(cls => {
        const students = allStudents.filter(s => s.class_id === cls.class_id);
        const offersCount = students.filter(s => s.offer_count > 0).length;
        const followupCount = students.filter(s => isStudentNeedsFollowUp(s)).length;
        const rate = students.length ? Math.round((offersCount / students.length) * 100) : 0;

        return `
            <div class="col-12 col-md-6 col-lg-4">
                <div class="card ui-class-card p-4 h-100 d-flex flex-column justify-content-between" onclick="openTeacherDashboard('${cls.class_id}')">
                    <div>
                        <div class="d-flex justify-content-between align-items-start mb-3 gap-2">
                            <span class="badge bg-primary py-2 px-3" style="font-size: 0.85rem;">${cls.department}</span>
                            ${followupCount > 0 ? `<span class="badge bg-warning text-dark py-2 px-3" style="font-size: 0.85rem;"><i class="bi bi-exclamation-triangle-fill"></i> 要フォロー ${followupCount}名</span>` : '<span class="badge bg-success py-2 px-3" style="font-size: 0.85rem;">順調</span>'}
                        </div>
                        <h3 class="fw-bold mb-1 fs-4">${cls.class_name} <span class="text-muted fs-6 fw-normal">(${cls.class_id})</span></h3>
                        <p class="text-muted mb-3" style="font-size: 0.95rem;">${cls.teacher_name}</p>
                    </div>
                    <div>
                        <div class="d-flex justify-content-between border-top pt-3 mb-3" style="font-size: 0.96rem;">
                            <span>在籍：<strong>${students.length}名</strong></span>
                            <span>内定者：<strong>${offersCount}名</strong>（${rate}%）</span>
                        </div>
                        <button type="button" class="btn btn-outline-primary w-100 fw-bold" onclick="event.stopPropagation(); openTeacherDashboard('${cls.class_id}')">
                            このクラスを選択 <i class="bi bi-arrow-right ms-1"></i>
                        </button>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

// =========================================================================
// 教員画面②：ダッシュボード ([ui-kpi-card], [chart-*], [tbl-teacher-students])
// =========================================================================
function openTeacherDashboard(classId) {
    appState.selectedClassId = classId;
    const cls = classMaster.find(c => c.class_id === classId);
    document.getElementById('ui-teacher-dash-title').innerText = `担任教員ダッシュボード（${cls.department} ${cls.class_name}）`;
    document.getElementById('ui-breadcrumb').innerText = `${cls.department} ${cls.class_name}`;

    const switcher = document.getElementById('select-teacher-class-switcher');
    switcher.innerHTML = classMaster.map(c =>
        `<option value="${c.class_id}" ${c.class_id === classId ? 'selected' : ''}>${c.department} ${c.class_name} (${c.class_id})</option>`
    ).join('');

    document.getElementById('section-teacher-class-select').style.display = 'none';
    document.getElementById('section-teacher-dashboard').style.display = 'block';

    resetTeacherSearch(false);
    renderTeacherKpiAndCharts();
    renderTblTeacherStudents();
}

function setTeacherFilterTab(tabKey, btnElement) {
    appState.teacherTab = tabKey;
    document.querySelectorAll('#ui-filter-tabs-teacher .nav-link').forEach(btn => btn.classList.remove('active'));
    btnElement.classList.add('active');
    renderTblTeacherStudents();
}

function resetTeacherSearch(shouldRender = true) {
    appState.teacherTab = "all";
    document.querySelectorAll('#ui-filter-tabs-teacher .nav-link').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.tab === 'all');
    });
    document.getElementById('input-search-teacher-name').value = "";
    document.getElementById('select-search-teacher-status').value = "";
    document.getElementById('select-sort-teacher').value = "risk";
    if (shouldRender) renderTblTeacherStudents();
}

function renderTeacherKpiAndCharts() {
    const students = allStudents.filter(s => s.class_id === appState.selectedClassId);
    const total = students.length;
    const offered = students.filter(s => s.offer_count > 0).length;
    const followup = students.filter(s => isStudentNeedsFollowUp(s)).length;
    const activeOnly = Math.max(0, total - offered - followup);
    const rate = total ? Math.round((offered / total) * 100) : 0;

    document.getElementById('kpi-total').innerText = total;
    document.getElementById('kpi-offers').innerText = offered;
    document.getElementById('kpi-rate').innerText = rate;
    document.getElementById('kpi-alert').innerText = followup;

    document.getElementById('tab-count-all').innerText = total;
    document.getElementById('tab-count-followup').innerText = followup;
    document.getElementById('tab-count-document').innerText = students.filter(s => s.applications.some(a => a.status === "書類選考")).length;
    document.getElementById('tab-count-interview').innerText = students.filter(s => s.applications.some(a => ["一次面接", "二次面接", "最終面接"].includes(a.status))).length;
    document.getElementById('tab-count-offered').innerText = offered;

    const jobCounts = {};
    students.forEach(s => {
        const jobLabel = s.desired_job || "未設定";
        jobCounts[jobLabel] = (jobCounts[jobLabel] || 0) + 1;
    });

    if (appState.offerChart) appState.offerChart.destroy();
    appState.offerChart = new Chart(document.getElementById('chart-offer-ratio'), {
        type: 'doughnut',
        data: {
            labels: [`内定獲得 (${offered}名)`, `活動中 (${activeOnly}名)`, `要フォロー (${followup}名)`],
            datasets: [{ data: [offered, activeOnly, followup], backgroundColor: ['#198754', '#0d6efd', '#ffc107'] }]
        },
        options: { maintainAspectRatio: false, plugins: { legend: { position: 'right', labels: { boxWidth: 14, font: { size: 12 } } } } }
    });

    if (appState.jobChart) appState.jobChart.destroy();
    appState.jobChart = new Chart(document.getElementById('chart-job-dist'), {
        type: 'bar',
        data: {
            labels: Object.keys(jobCounts),
            datasets: [{ label: '人数', data: Object.values(jobCounts), backgroundColor: '#0d6efd' }]
        },
        options: { maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { ticks: { stepSize: 1 } } } }
    });
}

function renderTblTeacherStudents() {
    const classStudents = allStudents.filter(s => s.class_id === appState.selectedClassId);
    const nameQuery = document.getElementById('input-search-teacher-name').value.trim().toLowerCase();
    const statusFilter = document.getElementById('select-search-teacher-status').value;

    const filtered = classStudents.filter(st => {
        if (appState.teacherTab === "followup" && !isStudentNeedsFollowUp(st)) return false;
        if (appState.teacherTab === "document" && !st.applications.some(a => a.status === "書類選考")) return false;
        if (appState.teacherTab === "interview" && !st.applications.some(a => ["一次面接", "二次面接", "最終面接"].includes(a.status))) return false;
        if (appState.teacherTab === "offered" && st.offer_count === 0) return false;

        if (nameQuery) {
            if (!st.name.toLowerCase().includes(nameQuery) && !st.student_number.toLowerCase().includes(nameQuery)) return false;
        }
        if (statusFilter && st.activity_status !== statusFilter) return false;
        return true;
    });

    const sortKey = document.getElementById('select-sort-teacher').value;
    filtered.sort((a, b) => sortKey === 'number' ? a.student_number.localeCompare(b.student_number) : sortKey === 'offers' ? b.offer_count - a.offer_count : a.updated_at.localeCompare(b.updated_at));
    const tbody = document.getElementById('tbody-teacher-students');
    if (filtered.length === 0) {
        tbody.innerHTML = `<tr><td colspan="8" class="text-center text-muted py-4 td-empty-row">該当する学生が見つかりませんでした。</td></tr>`;
        return;
    }

    tbody.innerHTML = filtered.map(st => {
        const daysDiff = calcDaysSinceUpdate(st.updated_at);
        const needFollow = daysDiff >= FOLLOWUP_THRESHOLD_DAYS;
        const appBadges = st.applications.length
            ? `<div class="ui-app-badge-group">${st.applications.map(a => `<span class="badge ${STATUS_BADGE_MAP[a.status] || 'bg-secondary'}">${a.company_name.slice(0, 9)}：${a.status}</span>`).join('')}</div>`
            : '<span class="text-muted">応募企業なし</span>';

        return `
            <tr class="clickable-row ${needFollow ? 'is-alert-row' : ''}" onclick="openStudentDetailModal(${st.student_id})">
                <td class="col-nowrap" data-label="学籍番号">${st.student_number}</td>
                <td class="fw-bold col-nowrap" data-label="氏名">${st.name} ${needFollow ? '<span class="badge bg-danger ms-1">要フォロー</span>' : ''}</td>
                <td class="col-nowrap" data-label="希望職種">${st.desired_job || '<span class="text-muted">未設定</span>'}</td>
                <td class="col-nowrap" data-label="活動状況"><span class="badge ${st.activity_status === '内定獲得' ? 'bg-success' : st.activity_status === '活動中' ? 'bg-primary' : 'bg-secondary'}">${st.activity_status}</span></td>
                <td data-label="現在の主な選考">${appBadges}</td>
                <td class="col-nowrap" data-label="応募 / 内定">${st.applied_count} 社 / <span class="fw-bold text-success">${st.offer_count} 社</span></td>
                <td class="col-nowrap" data-label="最終更新">${st.updated_at} <span class="${needFollow ? 'text-danger fw-bold' : 'text-muted'}">(${daysDiff}日前)</span></td>
                <td class="col-nowrap td-action-mobile" data-label="詳細・指導">
                    <button class="btn btn-sm btn-outline-dark text-nowrap py-1 px-2" onclick="event.stopPropagation(); openStudentDetailModal(${st.student_id})">
                        <i class="bi bi-file-earmark-text"></i> 詳細・指導記録
                    </button>
                </td>
            </tr>
        `;
    }).join('');
}

// =========================================================================
// 学生画面：検索・一覧描画（教員指導メモ表示対応）・追加・削除
// =========================================================================
function resetStudentSearch() {
    studentQuick = "all";
    document.querySelectorAll('#ui-student-kpi .stat-chip').forEach(b => b.classList.toggle('active', b.dataset.q === 'all'));
    document.getElementById('input-search-student-keyword').value = "";
    document.getElementById('select-search-student-status').value = "";
    renderTblStudentApps();
}

function renderTblStudentApps() {
    const student = getCurrentStudent();
    const apps = student ? student.applications : [];
    const keyword = document.getElementById('input-search-student-keyword').value.trim().toLowerCase();
    const statusFilter = document.getElementById('select-search-student-status').value;

    const filteredApps = apps.filter(app => {
        if (statusFilter && app.status !== statusFilter) return false;
        if (studentQuick === 'active' && !isActiveApp(app)) return false;
        if (studentQuick === 'offer' && app.status !== '内定') return false;
        if (studentQuick === 'week') { const n = daysUntil(app.next_event_date); if (n === null || n < 0 || n > 7) return false; }
        if (keyword) {
            const matchCompany = app.company_name.toLowerCase().includes(keyword);
            const matchJob = app.job_title.toLowerCase().includes(keyword);
            const matchMemo = (app.memo || "").toLowerCase().includes(keyword);
            const matchTeacherMemo = (app.teacher_memo || "").toLowerCase().includes(keyword);
            if (!matchCompany && !matchJob && !matchMemo && !matchTeacherMemo) return false;
        }
        return true;
    });

    filteredApps.sort((a, b) => {
        const pa = isActiveApp(a) ? 0 : 1, pb = isActiveApp(b) ? 0 : 1;
        if (pa !== pb) return pa - pb;
        return (a.next_event_date || "9999").localeCompare(b.next_event_date || "9999");
    });
    updateStudentKpi(apps);
    renderReminders();
    document.getElementById('ui-student-app-count').innerText = filteredApps.length;
    const tbody = document.getElementById('tbody-student-apps');

    if (filteredApps.length === 0) {
        tbody.innerHTML = `<tr><td colspan="7" class="text-center text-muted py-4 td-empty-row">該当する企業が見つかりませんでした。</td></tr>`;
        return;
    }

    tbody.innerHTML = filteredApps.map(app => `
        <tr>
            <td class="fw-bold col-nowrap" data-label="企業名">${app.company_name}</td>
            <td class="col-nowrap" data-label="志望職種">${app.job_title}</td>
            <td class="col-nowrap" data-label="選考ステータス"><div>${renderUiStatusBadge(app.status)}${renderStageBar(app.status)}</div></td>
            <td class="col-nowrap" data-label="次回選考日">${app.next_event_date ? `<span class="fw-bold">${app.next_event_date}</span>${renderDueBadge(app.next_event_date)}` : '<span class="text-muted">未定</span>'}</td>
            <td class="td-block-mobile" data-label="振り返りメモ">
                <div class="ui-memo-text">${app.memo || '<span class="text-muted">メモなし</span>'}</div>
            </td>
            <td class="td-block-mobile" data-label="教員からの指導メモ">
                ${app.teacher_memo
                    ? `<div class="p-2 rounded bg-primary-subtle text-dark border border-primary-subtle ui-memo-text"><i class="bi bi-chat-left-text-fill text-primary me-1"></i>${app.teacher_memo}</div>`
                    : '<span class="text-muted">まだ指導メモはありません</span>'}
            </td>
            <td class="col-nowrap td-action-mobile" data-label="操作">
                <div class="d-flex gap-2 flex-nowrap">
                    <button class="btn btn-sm btn-outline-primary text-nowrap py-1 px-2" onclick="openMemoModal(${app.id})">
                        <i class="bi bi-pencil-square"></i> 更新・詳細
                    </button>
                    <button class="btn btn-sm btn-outline-danger text-nowrap py-1 px-2" onclick="requestDeleteStudentCompany(${app.id})">
                        <i class="bi bi-trash"></i><span class="d-md-none ms-1">削除</span>
                    </button>
                </div>
            </td>
        </tr>
    `).join('');
}

function renderStudentGeneralTeacherNotes() {
    const student = getCurrentStudent();
    const list = document.getElementById('list-student-general-notes');
    if (!student || !student.general_notes.length) {
        list.innerHTML = `<li class="list-group-item text-muted">担任教員からの全体指導記録はまだありません。</li>`;
        return;
    }
    list.innerHTML = student.general_notes.map(n => `
        <li class="list-group-item py-3">
            <div class="d-flex justify-content-between align-items-center mb-1">
                <span class="badge bg-primary"><i class="bi bi-person-check-fill me-1"></i>担任アドバイス</span>
                <small class="text-muted">${n.created_at}</small>
            </div>
            <div class="text-dark mt-1" style="font-size: 0.95rem;">${n.note_text}</div>
        </li>
    `).join('');
}

function requestDeleteStudentCompany(id) {
    const student = getCurrentStudent();
    const target = student.applications.find(a => a.id === id);
    if (!target) return;

    appState.pendingDeleteAppId = id;
    document.getElementById('ui-delete-confirm-text').innerText = `「${target.company_name}」を応募企業一覧から削除しますか？`;
    const modal = new bootstrap.Modal(document.getElementById('mdl-delete-confirm'));
    modal.show();
}

document.getElementById('btn-confirm-delete-exec').addEventListener('click', () => {
    const id = appState.pendingDeleteAppId;
    if (!id) return;
    const student = getCurrentStudent();
    student.applications = student.applications.filter(a => a.id !== id);
    student.applied_count = student.applications.length;
    student.offer_count = student.applications.filter(a => a.status === "内定").length;
    appState.pendingDeleteAppId = null;

    bootstrap.Modal.getInstance(document.getElementById('mdl-delete-confirm')).hide();
    renderTblStudentApps();
    showToastMessage("応募企業を削除しました。", "secondary");
});

function saveNewCompany() {
    const company = document.getElementById('input-add-company').value.trim();
    const job = document.getElementById('input-add-job').value.trim();
    const status = document.getElementById('select-add-status').value;
    const date = document.getElementById('input-add-date').value;
    if (!company || !job) {
        showToastMessage("企業名と職種を入力してください。", "warning");
        return;
    }

    const student = getCurrentStudent();
    student.applications.push({
        id: Date.now(),
        company_name: company,
        job_title: job,
        status: status,
        next_event_date: date,
        memo: "",
        teacher_memo: ""
    });
    student.applied_count = student.applications.length;
    student.offer_count = student.applications.filter(a => a.status === "内定").length;
    renderTblStudentApps();
    bootstrap.Modal.getInstance(document.getElementById('mdl-company-add')).hide();
    document.getElementById('input-add-company').value = "";
    document.getElementById('input-add-job').value = "";
    document.getElementById('input-add-date').value = "";
    showToastMessage("新しい志望企業を登録しました。", "success");
}

// =========================================================================
// [mdl-memo-edit] 学生振り返りメモ編集＋教員指導メモ閲覧
// =========================================================================
function openMemoModal(id) {
    const student = getCurrentStudent();
    const app = student.applications.find(a => a.id === id);
    document.getElementById('input-edit-app-id').value = app.id;
    document.getElementById('mdl-memo-edit-title').innerText = `${app.company_name}（${app.job_title}）`;
    document.getElementById('select-edit-status').value = app.status;
    document.getElementById('input-edit-date').value = app.next_event_date;
    document.getElementById('textarea-edit-memo').value = app.memo;

    const teacherBox = document.getElementById('ui-student-teacher-memo-view');
    if (app.teacher_memo && app.teacher_memo.trim() !== "") {
        teacherBox.innerHTML = `<i class="bi bi-chat-quote-fill text-primary me-1"></i>${app.teacher_memo}`;
        teacherBox.classList.remove('text-muted');
    } else {
        teacherBox.innerHTML = `<span class="text-muted">この企業に対する教員からの指導メモはまだありません。</span>`;
    }

    document.getElementById('ui-ai-advice-text').innerText = "上のボタンを押すと、入力した反省メモをもとに次回面接への改善点を提案します。";
    new bootstrap.Modal(document.getElementById('mdl-memo-edit')).show();
}

function saveEditedMemo() {
    const student = getCurrentStudent();
    const id = Number(document.getElementById('input-edit-app-id').value);
    const app = student.applications.find(a => a.id === id);
    app.status = document.getElementById('select-edit-status').value;
    app.next_event_date = document.getElementById('input-edit-date').value;
    app.memo = document.getElementById('textarea-edit-memo').value;
    student.offer_count = student.applications.filter(a => a.status === "内定").length;
    renderTblStudentApps();
    bootstrap.Modal.getInstance(document.getElementById('mdl-memo-edit')).hide();
    showToastMessage("選考ステータスとメモを保存しました。", "success");
}

function renderAiAdvice() {
    document.getElementById('ui-ai-advice-text').innerHTML = `
        <span class="text-dark"><strong>【AIからの改善アドバイス】</strong><br>
        技術構成の説明では「結論（採用した技術）→ 理由（なぜそれを選んだか）→ 工夫した点」の順で30秒以内にまとめると、面接官に技術理解度がより明確に伝わります！</span>
    `;
}

// =========================================================================
// [mdl-student-detail] 教員指導記録・企業別指導メモ（スマホカード対応済み）
// =========================================================================
function openStudentDetailModal(studentId) {
    appState.detailStudentId = studentId;
    const student = allStudents.find(s => s.student_id === studentId);
    document.getElementById('mdl-student-detail-title').innerText = `学生詳細・指導記録：${student.name}（学籍番号：${student.student_number}）`;
    closeInlineCompanyMemo();
    renderTblDetailApps(student);
    renderGeneralTeacherNotes(student);
    new bootstrap.Modal(document.getElementById('mdl-student-detail')).show();
}

function renderTblDetailApps(student) {
    const tbody = document.getElementById('tbody-detail-apps');
    if (!student.applications.length) {
        tbody.innerHTML = `<tr><td colspan="6" class="text-center text-muted py-3 td-empty-row">まだ応募企業が登録されていません。</td></tr>`;
        return;
    }
    tbody.innerHTML = student.applications.map((app, idx) => `
        <tr>
            <td class="fw-bold col-nowrap" data-label="企業名">${app.company_name}</td>
            <td class="col-nowrap" data-label="職種">${app.job_title}</td>
            <td class="col-nowrap" data-label="ステータス">${renderUiStatusBadge(app.status)}</td>
            <td class="col-nowrap" data-label="次回予定">${app.next_event_date || '-'}</td>
            <td class="td-block-mobile" data-label="学生振り返りメモ">
                <div class="ui-memo-text">${app.memo || '<span class="text-muted">なし</span>'}</div>
            </td>
            <td class="td-block-mobile" data-label="教員指導メモ">
                <div class="ui-memo-cell">
                    <div class="ui-memo-text ${app.teacher_memo ? 'text-dark' : 'text-muted'}">
                        ${app.teacher_memo ? `<i class="bi bi-chat-left-text-fill text-primary me-1"></i>${app.teacher_memo}` : '未記入'}
                    </div>
                    <button class="btn btn-sm btn-outline-primary py-1 px-2 flex-shrink-0 text-nowrap" onclick="openInlineCompanyMemo(${idx})">編集</button>
                </div>
            </td>
        </tr>
    `).join('');
}

function openInlineCompanyMemo(companyIndex) {
    const student = allStudents.find(s => s.student_id === appState.detailStudentId);
    const app = student.applications[companyIndex];
    document.getElementById('input-target-company-idx').value = companyIndex;
    document.getElementById('ui-inline-memo-title').innerText = `【${app.company_name}】への教員指導メモ編集`;
    document.getElementById('input-company-teacher-memo').value = app.teacher_memo || "";
    document.getElementById('ui-inline-memo-editor').style.display = 'block';
    document.getElementById('input-company-teacher-memo').focus();
}

function closeInlineCompanyMemo() {
    document.getElementById('ui-inline-memo-editor').style.display = 'none';
}

function saveInlineCompanyMemo() {
    const student = allStudents.find(s => s.student_id === appState.detailStudentId);
    const idx = Number(document.getElementById('input-target-company-idx').value);
    student.applications[idx].teacher_memo = document.getElementById('input-company-teacher-memo').value.trim();
    renderTblDetailApps(student);
    closeInlineCompanyMemo();
    showToastMessage("企業別指導メモを保存しました（学生画面にも反映されます）。", "success");
}

function renderGeneralTeacherNotes(student) {
    const list = document.getElementById('list-general-teacher-notes');
    if (!student.general_notes.length) {
        list.innerHTML = `<li class="list-group-item text-muted">全体指導記録はまだありません。</li>`;
        return;
    }
    list.innerHTML = student.general_notes.map(n => `
        <li class="list-group-item py-3">
            <div class="small text-muted">${n.created_at}</div>
            <div class="mt-1">${n.note_text}</div>
        </li>
    `).join('');
}

function saveGeneralTeacherNote() {
    const input = document.getElementById('input-general-teacher-note');
    if (!input.value.trim()) return;
    const student = allStudents.find(s => s.student_id === appState.detailStudentId);
    const now = new Date();
    const pad = n => String(n).padStart(2, '0');
    const timestamp = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())} ${pad(now.getHours())}:${pad(now.getMinutes())}`;
    student.general_notes.unshift({ created_at: timestamp, note_text: input.value.trim() });
    input.value = "";
    renderGeneralTeacherNotes(student);
    showToastMessage("全体面談・指導記録を保存しました。", "success");
}
