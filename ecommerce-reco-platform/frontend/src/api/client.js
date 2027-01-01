import { useEffect, useState } from "react"

export function useApi(path) {
  const [request, setRequest] = useState({ path: null, data: null, error: "" })
  useEffect(() => {
    if (!path) return
    const controller = new AbortController()
    async function load() {
      try {
        const response = await fetch("/api" + path, { signal: controller.signal })
        const data = await response.json().catch(() => null)
        if (!response.ok) {
          throw new Error(typeof data?.detail === "string" ? data.detail : "The request could not be completed.")
        }
        if (!data) throw new Error("The API returned an empty response.")
        setRequest({ path, data, error: "" })
      } catch (error) {
        if (!controller.signal.aborted) setRequest({ path, data: null, error: error.message })
      }
    }
    load()
    return () => controller.abort()
  }, [path])

  return request.path === path
    ? { data: request.data, error: request.error, loading: false }
    : { data: null, error: "", loading: Boolean(path) }
}
