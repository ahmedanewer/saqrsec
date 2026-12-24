"use client";

import { useEffect, useState } from "react";

import { auth, type CurrentUser } from "@/lib/saqr-auth";

const FALLBACK: CurrentUser = {
  id: "1",
  name: "SAQRSEC",
  username: "saqrsec",
  email: "",
  avatar: "",
  role: "operator",
};

export function useCurrentUser(): CurrentUser {
  const [user, setUser] = useState<CurrentUser>(FALLBACK);

  useEffect(() => {
    const u = auth.getCurrentUser();
    if (u) setUser(u);
  }, []);

  return user;
}
