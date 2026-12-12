/**
 * Submit an application choice after an inline or menu button launch.
 * The API must validate initData, read its query_id, and build the result
 * from the authorized choice before calling Bot API answerWebAppQuery.
 */
window.answerWebAppQuery = async function answerWebAppQuery(backendUrl, choiceId) {
  const tg = window.Telegram?.WebApp;
  if (!tg?.initData || !tg.initDataUnsafe?.query_id) {
    throw new Error('This action requires a Telegram launch with a query ID.');
  }

  const response = await fetch(backendUrl, {
    method: 'POST',
    headers: {
      Authorization: 'tma ' + tg.initData,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ choiceId }),
  });

  if (!response.ok) {
    throw new Error('Could not send the choice (HTTP ' + response.status + ').');
  }
};
