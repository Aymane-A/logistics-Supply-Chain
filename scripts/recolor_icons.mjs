import fs from "node:fs";
import path from "node:path";

const dir = path.resolve("static/assets/icons");
for (const name of fs.readdirSync(dir).filter((file) => file.endsWith(".svg"))) {
  const file = path.join(dir, name);
  const source = fs.readFileSync(file, "utf8");
  fs.writeFileSync(file, source.replaceAll("#0F766E", "#1F3B60").replaceAll("#C27803", "#FFC24F"));
}
