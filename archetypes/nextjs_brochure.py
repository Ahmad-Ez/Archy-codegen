# archetypes/nextjs_brochure.py

def get_initial_state():
    """
    Returns the initial state for a Next.js App Router brochure site.
    """
    return {
        "projectConfig": {
            "outputPath": None,
            "projectName": "Climatech Website",
            "author": "Archy User",
            "version": "0.1.0",
            "stack": {
                "framework": "Next.js 14+ (App Router)",
                "language": "TypeScript",
                "styling": "Tailwind CSS",
                "deployment": "Vercel"
            }
        },
        "plan": {
            "description": "A high-performance, visually superior business brochure site.",
            "milestones": {
                "M1": {
                    "description": "Project Scaffolding & Infrastructure",
                    "tasks": {
                        "M1-T1": "Initialize Next.js project with TypeScript, Tailwind, and ESLint.",
                        "M1-T2": "Configure global styles, fonts (Next/Font), and metadata (SEO).",
                        "M1-T3": "Set up directory structure (app, components, lib, public)."
                    }
                },
                "M2": {
                    "description": "Component Library & Layout",
                    "tasks": {
                        "M2-T1": "Build Layout Components: Responsive Navbar and Footer.",
                        "M2-T2": "Build UI Atoms: Buttons, Inputs, Cards (Component Library).",
                        "M2-T3": "Build Page Sections: Hero (with next/image), Features, Content Block."
                    }
                },
                "M3": {
                    "description": "Page Composition",
                    "tasks": {
                        "M3-T1": "Implement Home Page (Landing) with strong visual hierarchy.",
                        "M3-T2": "Implement About Us Page.",
                        "M3-T3": "Implement Contact Us Page UI."
                    }
                },
                "M4": {
                    "description": "Interactivity & Backend",
                    "tasks": {
                        "M4-T1": "Create API Route (app/api/contact/route.ts) for form handling.",
                        "M4-T2": "Integrate Contact Form UI with API using React Hook Form + Zod.",
                        "M4-T3": "Final Polish: Accessibility check, Favicon, and OpenGraph tags."
                    }
                }
            }
        },
        "state": {
            "currentMilestone": "M1",
            "completedTasks": []
        }
    }

def get_prompt_additions():
    """
    Returns specific context for Next.js App Router development.
    """
    return """
--- Next.js Brochure Archetype Context ---
This project is a modern, static-first brochure website using **Next.js 14+ (App Router)** and **Tailwind CSS**.

### Technical Constraints & Standards:
1.  **Server Components**: Use React Server Components (RSC) by default. Only add `'use client'` to leaf components that require interactivity (hooks, event listeners).
2.  **Directory Structure**:
    - `app/`: Routes and page.tsx files.
    - `components/ui/`: Atomic, reusable design elements (Button, Input).
    - `components/layout/`: Structural elements (Navbar, Footer).
    - `components/sections/`: High-level page blocks (Hero, FeaturesGrid).
    - `lib/`: Utilities, constants, and types.
3.  **Styling**: Use Tailwind CSS utility classes exclusively. Ensure mobile-first responsive design.
4.  **Performance**: Use `next/image` for all images to prevent layout shift.
5.  **Forms**: The contact form must post JSON data to `/api/contact`.
"""

# Here is the directory structure the archetype aims to produce:
# /
# ├── app/
# │   ├── api/
# │   │   └── contact/
# │   │       └── route.ts      # Serverless function for email handling
# │   ├── about/
# │   │   └── page.tsx
# │   ├── contact/
# │   │   └── page.tsx
# │   ├── globals.css           # Tailwind directives
# │   ├── layout.tsx            # Wraps children in Navbar/Footer
# │   └── page.tsx              # Home page
# ├── components/
# │   ├── layout/
# │   │   ├── Navbar.tsx
# │   │   └── Footer.tsx
# │   ├── sections/             # Reusable page blocks
# │   │   ├── Hero.tsx
# │   │   └── FeatureGrid.tsx
# │   └── ui/                   # Shadcn-style primitives
# │       ├── Button.tsx
# │       ├── Input.tsx
# │       └── Card.tsx
# ├── lib/
# │   └── utils.ts
# └── public/                   # Static assets (images)

def get_custom_commands():
    return {}