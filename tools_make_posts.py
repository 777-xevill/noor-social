"""Writes content/posts/NN-slug.md for the 14 Noor story films (queue mode, file-name order).
Text comes from the films themselves: E:\\Editing\\projects\\2026-12-22-noor-stories (SETTINGS.md + scripts)."""
from pathlib import Path

FILMS = [
 ("01-river", "noor-river.mp4", "The River at Your Door", "A river at your door. Five times a day.", "Sahih al-Bukhari 528 (also Sahih Muslim 667)",
  "Every prayer is that river. Whatever the day leaves on you, you can wash again, five times, every day.",
  "Prayer times for wherever you are, and an adhan alert when each prayer begins.", ["Salah", "Prayer"]),
 ("02-cave3", "noor-cave3.mp4", "Three Men and the Rock", "A rock sealed three men inside a cave.", "Sahih al-Bukhari 2272",
  "Three deeds, done for Allah alone. And the rock rolled away.",
  "Call on Allah in every hour, with duas from Hisnul Muslim.", ["Dua", "Hadith"]),
 ("03-hundred", "noor-hundred.mp4", "The Man Who Kept Asking", "He killed a hundred people. Allah still forgave him.", "Sahih al-Bukhari 3470 (details from Sahih Muslim 2766)",
  "Who can stand between you and repentance? No one.",
  "The tasbih counter keeps count of your istighfar, one tap at a time.", ["Astaghfirullah", "Hadith"]),
 ("04-dog", "noor-dog.mp4", "Water for a Thirsty Dog", "Forgiven for giving water to a thirsty dog.", "Sahih al-Bukhari 2363 (also 173, 2466, 6009)",
  "Every living being. Every kindness. Allah sees it all. No kindness is ever too small.",
  "Read this hadith, and thousands more, in the hadith library, with a new hadith every day in Arabic and English.", ["Hadith", "Kindness"]),
 ("05-cloud", "noor-cloud.mp4", "The Voice in the Cloud", "A cloud was told to water one man's garden.", "Sahih Muslim 2984",
  "He shared what Allah gave him. And Allah sent the rain to his garden, by name.",
  "The Zakat calculator checks your savings against nisab, and shows what you owe.", ["Zakat", "Charity"]),
 ("06-gold", "noor-gold.mp4", "The Jar of Gold", "They found a jar of gold. Neither would keep it.", "Sahih al-Bukhari 3472",
  "Two men, arguing. Not to take, but to give. Honesty, even with a jar of gold in their hands.",
  "Look back on each day with a private journal that stays on your phone.", ["Honesty", "Hadith"]),
 ("07-camel", "noor-camel.mp4", "The Lost Camel", "Allah is more pleased when you turn back.", "Sahih Muslim 2747 (also Sahih al-Bukhari 6309)",
  "However far you have wandered, turn back to Him.",
  "The Qibla compass points you to the Kaaba, from wherever you stand.", ["Tawbah", "Qibla"]),
 ("08-branch", "noor-branch.mp4", "The Thorny Branch", "He moved a thorny branch. Allah forgave him.", "Sahih Muslim 1914 (also Sahih al-Bukhari 652, 2472)",
  "Not a big deed. Just a branch, moved out of the way. No good deed is too small to count.",
  "Each day, the journal lets you tick off the good you did.", ["GoodDeeds", "Hadith"]),
 ("09-garden", "noor-garden.mp4", "The People of the Garden", "They shut out the poor. By morning, it was gone.", "Quran 68:17-33",
  "Such is the punishment of this world. And the punishment of the Hereafter is greater, if they only knew.",
  "Open the tafsir under any ayah, and read what the scholars explained.", ["Quran", "Tafsir"]),
 ("10-sleepers", "noor-sleepers.mp4", "The Sleepers of the Cave", "They slept in a cave for 309 years.", "Quran 18:9-22, 18:25",
  "Allah let them be found, so people would know His promise is true.",
  "Listen to Surah Al-Kahf this Friday. Choose from twelve reciters, and keep it for offline listening.", ["SurahKahf", "Quran"]),
 ("11-twogardens", "noor-twogardens.mp4", "The Owner of Two Gardens", "He was sure his garden would last forever.", "Quran 18:32-44",
  "There, all authority belongs to Allah, the Truth. He is best in reward, and best in outcome.",
  "Read every ayah with its meaning: the Arabic, the English, and word by word, side by side.", ["Quran", "SurahKahf"]),
 ("12-ship", "noor-ship.mp4", "The People of the Ship", "One hole in the ship. Everyone on board drowns.", "Sahih al-Bukhari 2493",
  "We are all on one ship. When we stop a wrong, gently, we save everyone.",
  "Mark your five prayers in the tracker, and keep your streak, one day at a time.", ["Hadith", "Salah"]),
 ("13-merchant", "noor-merchant.mp4", "The Merchant Who Forgave", "Almost no good found. Except one habit.", "Sahih al-Bukhari 2078 (also 3480; Sahih Muslim 1561)",
  "He went easy on people. And Allah went easy on him.",
  "Record each sadaqah and zakat in a private log that stays on your phone.", ["Sadaqah", "Hadith"]),
 ("14-rain", "noor-rain.mp4", "Rain on Three Lands", "The same rain fell on three kinds of land.", "Sahih al-Bukhari 79",
  "The rain is the same for everyone. What changes is the land. So be the good soil.",
  "Lessons on Al-Fatiha and the short surahs you pray with, word by word.", ["Quran", "Hadith"]),
]

out = Path(__file__).parent / "content" / "posts"
out.mkdir(parents=True, exist_ok=True)
for key, media, title, hook, source, lesson, feature, tags in FILMS:
    hashtags = ["Noor", "IslamicStories"] + tags + ["Islam", "Muslim"]
    body = f"{hook}\n\n{lesson}\n\nSource: {source}\n\nIn the Noor app: {feature}\n"
    (out / f"{key}.md").write_text(
        "---\n"
        f'title: "{title} | Noor"\n'
        f"media: [{media}]\n"
        f"hashtags: [{', '.join(hashtags)}]\n"
        "---\n" + body, encoding="utf-8")
print(len(FILMS), "posts written")
