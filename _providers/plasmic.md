---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Plasmic Agentic Access
  operation_count: 6
  slug: plasmic-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: Browser-based visual builder where designers and developers compose pages, components, and design systems. Outputs are consumed downstream by the Loader, Codegen, and CMS APIs.
  name: Plasmic Studio
  slug: studio
- description: Runtime fetching API used by React, Next.js, and Gatsby integrations to pull Studio-published pages and components into a host app. Supports server-side rendering, incremental static regeneration, and
  name: Plasmic Loader (Headless API)
  slug: loader
- description: Generates React source code from a Plasmic project, synced into the host repository via the Plasmic CLI. Produces editable presentational components alongside skeleton wrappers for app code.
  name: Plasmic Codegen API
  slug: codegen
- description: Headless content API for structured data managed inside Plasmic. Supports reading and writing rows in models defined in Studio, used to power data bindings inside Plasmic pages or external apps.
  name: Plasmic CMS API
  slug: cms
- description: Command-line tool (plasmicapp/cli) for authenticating against Plasmic and syncing generated code into a repository. Commands include `plasmic auth`, `plasmic sync`, and `plasmic watch`.
  name: Plasmic CLI
  slug: cli
- description: React loader and components for embedding Plasmic-built pages inside React apps.
  name: Plasmic React Integration
  slug: react
- description: Next.js loader supporting both pages and app router. Used to render Plasmic-managed pages with SSR/SSG/ISR.
  name: Plasmic Next.js Integration
  slug: nextjs
- description: Gatsby plugin loader for embedding Plasmic-built pages inside Gatsby sites.
  name: Plasmic Gatsby Integration
  slug: gatsby
- description: Model Context Protocol server exposing Plasmic project context to AI agents and IDE assistants.
  name: Plasmic MCP Server
  slug: mcp
- baseURL: https://studio.plasmic.app/
  baseurl_source: declared
  description: Query and count items in a CMS model.
  name: Plasmic Items API
  slug: plasmic-items-api
- baseURL: https://studio.plasmic.app/
  baseurl_source: declared
  description: Create, update, publish, and delete CMS rows.
  name: Plasmic Rows API
  slug: plasmic-rows-api
artifact_total: 21
collections:
- collection_type: open
  name: Plasmic CMS Items API
  slug: open-plasmic-items-api
- collection_type: open
  name: Plasmic CMS Items Rows API
  slug: open-plasmic-rows-api
- collection_type: open
  name: Plasmic CMS API
  slug: open-plasmic
common:
- group: commercial
  href: https://artifacts.apis.io/plasmic/plans/plasmic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plasmic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/plasmic/rate-limits/plasmic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plasmic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plasmic/finops/plasmic-finops.yml
  title: ''
  type: FinOps
  url: finops/plasmic-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/plasmicapp/plasmic/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/plasmicapp/plasmic/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/plasmicapp/plasmic/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/plasmic/agentic-access/plasmic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plasmic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/plasmic/security/plasmic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plasmic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plasmic/authentication/plasmic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plasmic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.plasmic.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plasmic.app/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/plasmicapp/plasmic
- group: operate
  title: ''
  type: Forums
  url: https://forum.plasmic.app/
- group: operate
  title: ''
  type: Slack
  url: https://plasmic.app/slack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plasmicapp
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/plasmicapp
- group: company
  title: ''
  type: Blog
  url: https://www.plasmic.app/blog/feed.xml
created: '2026-05-23'
description: Plasmic is a visual builder and headless CMS for front-end development. Designers and developers compose pages and components in Plasmic Studio, then ship them via either the Headless API (Loader) for runtime fetching or the Codegen pipeline for generated React/Next.js/Gatsby source. The platform also exposes a CMS for structured content, a CLI for code synchronization, and a REST API for programmatic access. Open source components live under the plasmicapp GitHub organization.
finops:
- has_sources: false
  method: generated
  name: Plasmic Finops
  primary_unit: ''
  service_category: API
  slug: plasmic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plasmic.png
layout: provider
modified: '2026-05-23'
name: Plasmic
nav: Providers
network: true
overview: 'Plasmic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Items API, Rows API, and 9 more. Tagged areas include Visual Builder, Headless CMS, React, Next.js, and Gatsby.


  The Plasmic catalog on APIs.io includes 1 Spectral governance ruleset.


  Plasmic''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 13 more developer resources.'
plans:
- name: Plasmic Plans Pricing
  plan_count: 1
  slug: plasmic-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Plasmic Rate Limits
  slug: plasmic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Plasmic API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: plasmic-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: -0.37
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 25.0
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plasmic/plasmic-2026-06-20T191800.png
security:
- kind: authentication
  name: Plasmic Authentication
  slug: plasmic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Plasmic Domain Security
  slug: plasmic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plasmic
tags:
- Visual Builder
- Headless CMS
- React
- Next.js
- Gatsby
- Low-Code
- Frontend
website: https://www.plasmic.app/
---
