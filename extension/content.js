chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === "getMedia") {
    const v = document.querySelector("video");
    const i = document.querySelector("img[src]");
    if (v && v.src) sendResponse({ url: v.src, type: "video" });
    else if (i) sendResponse({ url: i.src, type: "image" });
    else sendResponse(null);
  }
  return true;
});