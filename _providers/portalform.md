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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/portalform/hosts/portalform-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portalform-hosts.yml
- group: other
  href: https://artifacts.apis.io/portalform/vendors/portalform-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portalform-vendors.yml
- group: auth
  href: https://artifacts.apis.io/portalform/security/portalform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portalform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portalform.com/
coverage:
  checked: '2026-12-23'
  detail: portalform.com lists only end-user apps (sm, Yap, Buddy, Nudge, Vaulty) with no docs or API, and its one API product, Fiber, now announces on fiber.dev that it was acquired by Overjoy in August 2025, its docs host docs.fibersyncs.com no longer resolving.
  evidence:
  - status: 200
    url: https://portalform.com/
  - status: 404
    url: https://portalform.com/llms.txt
  - status: 200
    url: https://fiber.dev/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Portalform Inc. is a Y Combinator W23 company "working on intelligent tools for thought and action". Its site lists end-user products: sm, a macOS session manager for CLI coding agents; Yap, a macOS vlogging app; Buddy, an activity and location tracker; Nudge, a desktop focus assistant; and Vaulty, end-to-end encrypted cloud storage. Its earlier product Fiber (fiber.dev), an ETL service that synced customer data from third-party APIs, was acquired by Overjoy in August 2025. Portalform publishes no public API, SDK or developer portal.'
layout: provider
modified: '2026-12-23'
name: Portalform
nav: Providers
network: true
overview: Portalform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Productivity, macOS, and AI Agents.
random_paper: 14
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portalform Domain Security
  slug: portalform-domain-security
  summary_line: TLSv1.3 · HSTS
slug: portalform
tags:
- Company
- Developer Tools
- Productivity
- macOS
- AI Agents
- Y Combinator
website: https://portalform.com/
---
