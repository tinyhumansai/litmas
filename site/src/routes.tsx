import type { ReactNode } from "react"
import repository from "virtual:repository"

import { sourceOf } from "@/lib/sources"

export type Route = {
  path: string
  title: string
  about: string
  /** The page fills the window, so it has no footer. */
  bare?: boolean
  /** Downloads what the page needs, so that it can then be drawn at once. */
  load(address: string): Promise<ReactNode>
}

const programs = [
  ...repository.library.map((program) => ({ ...program, folder: "library" })),
  ...repository.examples
    .filter(({ file }) => file.startsWith("examples/experiments/"))
    .map((program) => ({ ...program, folder: "experiments" })),
]

export const routes: Route[] = [
  {
    path: "/",
    title: "Chemlean: a programming language to understand our world",
    about:
      "A simple, agent-friendly programming language to understand our world. Specialized for chemistry, physics, and quantum mechanics.",
    load: async () => {
      const { default: Home } = await import("@/pages/home")
      return <Home />
    },
  },
  {
    path: "/play/",
    title: "Playground",
    about: "Write a Chemlean program and check it in your browser.",
    bare: true,
    load: async () => {
      const { default: Play } = await import("@/pages/play")
      return <Play />
    },
  },
  {
    path: "/library/",
    title: "The library",
    about:
      "The laws of nature as programs, from quarks to the cosmos, and what each rests on.",
    load: async () => {
      const { default: Library } = await import("@/pages/library")
      return <Library />
    },
  },
  {
    path: "/experiments/",
    title: "Experiments",
    about: "Famous experiments, done again as programs that you can run.",
    load: async (address) => {
      const { default: Experiments } = await import("@/pages/experiments")
      return <Experiments path={address} />
    },
  },
  {
    path: "/decisions/",
    title: "Decisions",
    about: "Why Chemlean is the way it is, one decision at a time.",
    load: async (address) => {
      const { default: Decisions } = await import("@/pages/decisions")
      return <Decisions path={address} />
    },
  },
  {
    path: "/agents/",
    title: "Use it with an agent",
    about: "A prompt that lets an agent write science and check it.",
    load: async (address) => {
      const { default: Agents } = await import("@/pages/agents")
      return <Agents path={address} />
    },
  },
  {
    path: "/community/",
    title: "Get involved",
    about: "Ask in the forum, report a mistake, or add to the library.",
    load: async (address) => {
      const { default: Community } = await import("@/pages/community")
      return <Community path={address} />
    },
  },
  ...repository.documents.map(({ file, path, title, about }): Route => ({
    path,
    title,
    about,
    load: async (address) => {
      const [{ default: DocumentPage }, source] = await Promise.all([
        import("@/pages/document"),
        sourceOf(file),
      ])
      return (
        <DocumentPage
          key={file}
          path={address}
          title={title}
          file={file}
          source={source}
        />
      )
    },
  })),
  ...programs.map(({ file, name, title, about, folder }): Route => ({
    path: `/${folder}/${name}/`,
    title,
    about: about.replaceAll("`", ""),
    load: async (address) => {
      const [{ default: ProgramPage }, source] = await Promise.all([
        import("@/pages/program"),
        sourceOf(file),
      ])
      return (
        <ProgramPage
          key={file}
          path={address}
          name={name}
          title={title}
          file={file}
          source={source}
        />
      )
    },
  })),
]

export const missing: Route = {
  path: "/404.html",
  title: "There is no page here",
  about: "",
  load: async () => {
    const { default: NotFound } = await import("@/pages/not-found")
    return <NotFound />
  },
}

/** The route for an address such as `/totum/library/gases/`. */
export function routeFor(address: string): Route {
  const path = `/${address.slice(import.meta.env.BASE_URL.length)}`
  const whole = path.endsWith("/") ? path : `${path}/`
  return routes.find((route) => route.path === whole) ?? missing
}

export function pageTitle(route: Route): string {
  return route.path === "/" ? route.title : `${route.title} | Chemlean`
}
