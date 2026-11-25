
const checkApiButton = document.getElementById('checkApiButton');
const resultElement = document.getElementById('result');

checkApiButton.addEventListener('click', async () => {
    checkApiButton.disabled = true;
    resultElement.textContent = 'APIに接続しています...';

    try {
        const response = await fetch('/api/health');

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || 'API通信に失敗しました');
        }

        resultElement.innerHTML = '';

        const message = document.createElement('p');
        message.textContent = result.message;

        const status = document.createElement('p');
        status.textContent = `状態：${result.data.status}`;

        resultElement.append(message, status);

        resultElement.classList.remove('text-danger');
        resultElement.classList.add('text-success');

    } catch (error) {
        resultElement.textContent = `エラー：${error.message}`;

        resultElement.classList.remove('text-success');
        resultElement.classList.add('text-danger');

    } finally {
        checkApiButton.disabled = false;
    }
});
