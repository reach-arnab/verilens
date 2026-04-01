chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "verilens-scan",
    title: "Scan with VeriLens",
    contexts: ["image", "video"]
  });
});
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === "verilens-scan")
    chrome.tabs.sendMessage(tab.id, { action: "scanTarget", url: info.srcUrl, type: info.mediaType });
});