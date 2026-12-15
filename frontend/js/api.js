
/**
 * JSM 共通API通信処理
 */

"use strict";

window.JSMApi = (() => {
    const API_BASE_URL = "/api";

    /**
     * APIリクエスト
     * @param {string} endpoint APIのURL
     * @param {object} options fetchオプション
     * @returns {Promise<object>}
     */
    async function request(endpoint, options = {}) {
        let response;

        try {
            response = await fetch(`${API_BASE_URL}${endpoint}`, {
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    ...options.headers
                },
                ...options
            });
        } catch (error) {
            throw new Error("サーバーに接続できませんでした。通信環境を確認してください。");
        }

        let result;

        try {
            result = await response.json();
        } catch (error) {
            throw new Error("サーバーから正しい応答を受信できませんでした。");
        }

        if (!response.ok || result.success !== true) {
            throw new Error(
                result.message || "リクエストに失敗しました。"
            );
        }

        return result;
    }

    /**
     * POSTリクエスト
     */
    async function post(endpoint, data) {
        return request(endpoint, {
            method: "POST",
            body: JSON.stringify(data)
        });
    }

    /**
     * GETリクエスト
     */
    async function get(endpoint) {
        return request(endpoint, {
            method: "GET"
        });
    }

    return {
        request,
        get,
        post
    };
})();
