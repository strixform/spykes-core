const DEFAULT_BASE_URL = "http://localhost:3000"

export function getBaseUrl() {
  if (process.env.NEXT_PUBLIC_APP_URL) {
    return process.env.NEXT_PUBLIC_APP_URL
  }
  return DEFAULT_BASE_URL
}

export async function apiFetch(path: string, init?: RequestInit) {
  const base = getBaseUrl()
  const url = `${base}${path}`

  const res = await fetch(url, {
    cache: "no-store",
    ...init,
  })

  if (!res.ok) {
    throw new Error(`API error: ${res.status}`)
  }

  return res.json()
}
