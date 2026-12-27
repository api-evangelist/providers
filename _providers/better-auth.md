---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Core TypeScript library distributed as the `better-auth` npm package. Configured in the application backend to expose sign-in / sign-up / session endpoints that the developer mounts under their own do
  name: Better Auth Library
  slug: library
- description: Project initialization and schema-migration CLI invoked with `npx @better-auth/cli` (or `npx auth init`). Generates database schema, configures the auth route handler, and scaffolds plugin wiring.
  name: Better Auth CLI
  slug: cli
- description: First-party plugin ecosystem covering two-factor authentication, passkeys, magic link, organizations and teams, API keys, generic OAuth, JWT, OpenAPI, admin, and SSO (SAML / OIDC). Plugins extend both
  name: Better Auth Plugins
  slug: plugins
- description: Optional managed dashboard at dash.better-auth.com. Adds user management UI, audit logs, security signals (breached-password lookups, bot protection, brute-force detection), and enterprise features su
  name: Better Auth Dashboard (Managed)
  slug: dashboard
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/better-auth/plans/better-auth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/better-auth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/better-auth/rate-limits/better-auth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/better-auth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/better-auth/finops/better-auth-finops.yml
  title: ''
  type: FinOps
  url: finops/better-auth-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/better-auth/better-auth/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/better-auth/better-auth/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/better-auth/better-auth/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/better-auth/better-auth/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/better-auth/better-auth/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/better-auth/better-auth/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/better-auth/security/better-auth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-auth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.better-auth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.better-auth.com/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/better-auth/better-auth
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/better-auth
- group: build
  title: ''
  type: Package
  url: https://www.npmjs.com/package/better-auth
- group: other
  title: ''
  type: Dashboard
  url: https://dash.better-auth.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/better-auth
- group: company
  title: ''
  type: Blog
  url: https://better-auth.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/better-auth/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/better-auth/agent-auth-protocol
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/better-auth/agent-auth
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/better-auth/better-auth-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/better-auth/better-icons
created: '2026-05-23'
description: Better Auth is a framework-agnostic authentication and authorization library for TypeScript. Unlike hosted identity providers, Better Auth runs inside the developer's own application against their own database (Postgres, MySQL, SQLite, MongoDB via adapters). The core library supports credential, social, magic-link, OTP, passkey, and SSO sign-in, with plugins for organizations / teams / RBAC, API keys, two-factor authentication, JWT, generic OAuth, SAML / SSO, and SCIM. It integrates with Next.js, Nuxt, SvelteKit, Astro, Hono, and 20+ other frameworks. An optional managed dashboard with audit logs, breached-password detection, bot-protection, and self-service enterprise SSO is available at dash.better-auth.com.
finops:
- has_sources: false
  method: generated
  name: Better Auth Finops
  primary_unit: ''
  service_category: API
  slug: better-auth-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/better-auth.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.better-auth.com over HTTP; 2 tools listed.
  name: Better Auth MCP Server
  slug: better-auth
modified: '2026-09-16'
name: Better Auth
nav: Providers
network: true
overview: 'Better Auth is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Authentication, Authorization, TypeScript, Library, and Open Source.


  Better Auth''s developer surface includes documentation, GitHub presence, engineering blog, and 20 more developer resources.'
plans:
- name: Better Auth Plans Pricing
  plan_count: 1
  slug: better-auth-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Better Auth Rate Limits
  slug: better-auth-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 8.35
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 80.0
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 100.0
  previous_composite: 23.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better-auth/better-auth-2026-10-11T182828.png
security:
- kind: domain-security
  name: Better Auth Domain Security
  slug: better-auth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better-auth
tags:
- Authentication
- Authorization
- TypeScript
- Library
- Open Source
- SSO
- Passkeys
- Identity Federation
website: https://www.better-auth.com/
---
