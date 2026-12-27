---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Rollup''s REST API for programmatic access to the hardware engineering collaboration platform. Authenticated with API keys or OAuth tokens; supports pagination and websockets. The API host resolves to '
  name: Rollup API
  slug: rollup-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://rollup.ai/
- group: company
  title: ''
  type: Blog
  url: https://rollup.ai/blog
- group: auth
  href: https://artifacts.apis.io/rollup-ai/security/rollup-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rollup-ai-domain-security.yml
created: '2026-07-17'
description: Rollup is a browser-based, real-time collaboration platform for engineering teams building complex hardware. It supports the full hardware development lifecycle across modular tools for systems engineering, systems modeling, requirements management, technical documentation, CAD viewing, and design reviews, with modules that interlink so changes propagate across a project. Rollup markets first-class APIs and developer-friendly features so teams can integrate it into new and existing systems; the platform exposes a REST API (authenticated with API keys or OAuth tokens) with pagination and websockets. Rollup serves early-stage hardware companies from small satellite builders to robotics firms, and offers Self-hosted and GovCloud options for ITAR/EAR export-controlled data. The company is backed by Andreessen Horowitz (a16z) and Thiel Capital ($5.6M seed) and was surfaced in the API Evangelist network as an a16z portfolio company.
image: https://rollup.ai/favicon.ico
layout: provider
modified: '2026-07-21'
name: Rollup AI
nav: Providers
network: true
overview: 'Rollup AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware Engineering, Systems Engineering, Requirements Management, and PLM.


  Rollup AI''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.97
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rollup-ai/rollup-ai-2026-09-02T154142.png
security:
- kind: domain-security
  name: Rollup AI Domain Security
  slug: rollup-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rollup-ai
tags:
- Company
- Hardware Engineering
- Systems Engineering
- Requirements Management
- PLM
- Collaboration
- CAD
- Aerospace
- Robotics
- Developer Tools
website: https://rollup.ai/
---
