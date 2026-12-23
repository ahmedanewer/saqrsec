// Usage: node --import ./scripts/saqr-register-alias.mjs --test ...
import { register } from "node:module";

register("./saqr-alias-loader.mjs", import.meta.url);
