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
api_count: 1
apis:
- description: Industrial Next platform API (no public documentation)
  name: Industrial Next API
  slug: industrial-next-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/industrial-next/hosts/industrial-next-hosts.yml
  title: ''
  type: Hosts
  url: hosts/industrial-next-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://industrialnext.ai/team
- group: auth
  href: https://artifacts.apis.io/industrial-next/security/industrial-next-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/industrial-next-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.industrialnext.ai
- group: docs
  title: ''
  type: Documentation
  url: https://industrialnext.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://industrialnext.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://industrialnext.ai/
- group: operate
  title: ''
  type: Support
  url: https://industrialnext.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://industrialnext.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://industrialnext.ai/privacy
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://industrialnext.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Industrial Next builds AI‑driven robotic work cells for manufacturing, offering AI‑defined factories that can retool in hours instead of weeks. Their platform uses foundation models to handle product variation in real time, enabling flexible, modular work cells and simulation‑to‑real deployment for industrial automation.
image: https://industrialnext.ai/images/hero-robot.jpg
layout: provider
modified: '2026-12-17'
name: Industrial Next
nav: Providers
network: true
overview: 'Industrial Next is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Manufacturing, Work Cells, Simulation, and Foundation Models.


  Industrial Next''s developer surface includes documentation, API reference, getting-started guide, support, and 6 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 17.9
      score: 10.2
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Industrial Next Domain Security
  slug: industrial-next-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: industrial-next
tags:
- AI Manufacturing
- Work Cells
- Simulation
- Foundation Models
website: https://www.industrialnext.ai
---
