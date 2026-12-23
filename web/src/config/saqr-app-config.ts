import { t } from "@/i18n";

import packageJson from "../../package.json";

const currentYear = new Date().getFullYear();

export const APP_CONFIG = {
  name: "SAQRSEC",
  version: packageJson.version,
  copyright: `© ${currentYear}, SAQRSEC.`,
  meta: {
    title: t("SAQRSEC — Autonomous Penetration Testing Console"),
    description: t("Console for the LLM-driven autonomous penetration testing system"),
  },
};
