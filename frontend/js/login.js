
/**
 * JSM ログイン画面
 */

"use strict";

document.addEventListener("DOMContentLoaded", () => {

    const loginForm = document.getElementById("ui-login-form");
    const loginIdInput = document.getElementById("ui-login-id");
    const passwordInput = document.getElementById("ui-login-password");

    const passwordToggle = document.getElementById("ui-password-toggle");
    const loginButton = document.getElementById("ui-login-submit");

    const errorMessage = document.getElementById("ui-login-error");
    const loginIdError = document.getElementById("ui-login-id-error");
    const passwordError = document.getElementById("ui-login-password-error");

    /**
     * エラーメッセージを初期化
     */
    function clearErrors() {
        errorMessage.textContent = "";
        errorMessage.hidden = true;

        loginIdError.textContent = "";
        loginIdError.hidden = true;

        passwordError.textContent = "";
        passwordError.hidden = true;
    }

    /**
     * 共通エラー表示
     */
    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.hidden = false;
    }

    /**
     * 入力値の検証
     */
    function validateLoginForm() {
        let isValid = true;

        clearErrors();

        if (!loginIdInput.value.trim()) {
            loginIdError.textContent = "ログインIDを入力してください。";
            loginIdError.hidden = false;
            isValid = false;
        }

        if (!passwordInput.value) {
            passwordError.textContent = "パスワードを入力してください。";
            passwordError.hidden = false;
            isValid = false;
        }

        return isValid;
    }

    /**
     * パスワード表示切り替え
     */
    function togglePasswordVisibility() {
        const isPassword = passwordInput.type === "password";

        passwordInput.type = isPassword ? "text" : "password";

        passwordToggle.textContent = isPassword ? "非表示" : "表示";
        passwordToggle.setAttribute(
            "aria-label",
            isPassword ? "パスワードを非表示" : "パスワードを表示"
        );
        passwordToggle.setAttribute(
            "aria-pressed",
            String(isPassword)
        );
    }

    /**
     * ロールに応じた遷移先を取得
     */
    function getRedirectPath(user) {

        if (user.must_change_password) {
            return "/pages/password-change.html";
        }

        switch (user.role) {

            case "administrator":
                return "/pages/admin-users.html";

            case "student":
                return "/pages/student-home.html";

            case "teacher":
                return "/pages/teacher-class-select.html";

            default:
                throw new Error("利用者情報を確認できませんでした。");
        }
    }

    /**
     * ログイン処理
     */
    async function handleLogin(event) {
        event.preventDefault();

        if (!validateLoginForm()) {
            return;
        }

        loginButton.disabled = true;
        loginButton.textContent = "ログイン中...";

        try {

            const response = await JSMApi.post("/auth/login", {
                login_id: loginIdInput.value.trim(),
                password: passwordInput.value
            });

            const user = response.data;

            if (!user || !user.role) {
                throw new Error("ログイン情報を取得できませんでした。");
            }

            const redirectPath = getRedirectPath(user);

            window.location.href = redirectPath;

        } catch (error) {

            /*
             * 認証失敗時はIDの存在有無を推測できない
             * 共通メッセージを表示する。
             */
            if (error.message === "ログインIDまたはパスワードが正しくありません") {
                showError("ログインIDまたはパスワードが正しくありません。");
            } else {
                showError(error.message || "ログインに失敗しました。");
            }

        } finally {

            loginButton.disabled = false;
            loginButton.textContent = "ログイン";

        }
    }

    // イベント登録
    passwordToggle.addEventListener("click", togglePasswordVisibility);

    loginForm.addEventListener("submit", handleLogin);

    // 初期フォーカス
    loginIdInput.focus();

});
