// 텍스트 카운트 화면 로직

const textInput = document.getElementById("text-input");
const countButton = document.getElementById("count-button");
const charCountEl = document.getElementById("char-count");
const charCountNoSpaceEl = document.getElementById("char-count-no-space");
const sentenceCountEl = document.getElementById("sentence-count");

async function requestCount(text) {
  const response = await fetch("/api/count", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });

  if (!response.ok) {
    throw new Error(`카운트 요청 실패: ${response.status}`);
  }

  return response.json();
}

async function handleCountClick() {
  try {
    const result = await requestCount(textInput.value);
    charCountEl.textContent = result.char_count;
    charCountNoSpaceEl.textContent = result.char_count_no_space;
    sentenceCountEl.textContent = result.sentence_count;
  } catch (error) {
    alert("카운트 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요.");
    console.error(error);
  }
}

countButton.addEventListener("click", handleCountClick);
