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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Figma and Adobe XD plugin that tags layers, applies responsive behavior, and exports production-ready front-end code (React, Next.js, HTML/CSS, React Native, Gatsby). Acts as the primary entry point i
  name: Locofy Lightning
  slug: lightning
- description: Web-based workspace for refining AI-generated components and screens, wiring data and interactivity, and exporting or syncing code to a Git repository. Sits downstream of Lightning in the design-to-co
  name: Locofy Builder
  slug: builder
- description: AI layer that powers automatic tagging, responsive layout suggestions, component detection, and code generation across Lightning and Builder. Exposed through the products rather than a standalone publ
  name: Locofy AI
  slug: ai
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/locofy/plans/locofy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locofy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/locofy/rate-limits/locofy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/locofy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/locofy/finops/locofy-finops.yml
  title: ''
  type: FinOps
  url: finops/locofy-finops.yml
- group: auth
  href: https://artifacts.apis.io/locofy/security/locofy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locofy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.locofy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.locofy.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/locofy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Locofy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LocofyAI
- group: company
  title: ''
  type: Blog
  url: https://www.locofy.ai/blog
created: '2026-05-23'
description: Locofy.ai is an AI-assisted design-to-code platform that converts Figma and Adobe XD designs into production-ready front-end code. The flagship product Locofy Lightning is a Figma/Adobe XD plugin that tags designs and exports responsive code; Locofy Builder is a web-based workspace for refining the generated app, wiring data, and shipping to repositories. Output targets include React, Next.js, React Native, HTML/CSS, and Gatsby. The platform is primarily delivered as plugins and a web app rather than a public REST API.
finops:
- has_sources: false
  method: generated
  name: Locofy Finops
  primary_unit: ''
  service_category: API
  slug: locofy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/locofy.png
layout: provider
modified: '2026-05-23'
name: Locofy
nav: Providers
network: true
overview: 'Locofy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Design to Code, Figma, Adobe XD, Frontend, and AI Code Generation.


  Locofy''s developer surface includes documentation, GitHub presence, engineering blog, and 7 more developer resources.'
plans:
- name: Locofy Plans Pricing
  plan_count: 1
  slug: locofy-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Locofy Rate Limits
  slug: locofy-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locofy/locofy-2026-06-20T184650.png
security:
- kind: domain-security
  name: Locofy Domain Security
  slug: locofy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: locofy
tags:
- Design to Code
- Figma
- Adobe XD
- Frontend
- AI Code Generation
- Low-Code
website: https://www.locofy.ai/
---
