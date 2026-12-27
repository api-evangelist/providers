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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Stylelock platform providing AI‑powered style locking and asset generation.
  name: Stylelock API
  slug: stylelock-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stylelock-dev/llms/stylelock-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stylelock-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/stylelock-dev/well-known/stylelock-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stylelock-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stylelock-dev/hosts/stylelock-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stylelock-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stylelock-dev/vendors/stylelock-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stylelock-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stylelock-dev/security/stylelock-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stylelock-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stylelock.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://stylelock.dev/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stylelock.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stylelock.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://stylelock.dev/support
coverage:
  checked: '2026-11-26'
  detail: API reference page returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://stylelock.dev/api.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stylelock provides an AI‑powered platform that locks a visual style and then generates all brand assets—icons, favicons, social images, illustrations, and more—automatically keeping them on‑brand. Users can explore styles, lock a preferred look, and integrate the service via API or MCP to produce assets in CI pipelines, editors, and other tools without manual design work.
image: https://stylelock.dev/og-card.png?v=729bacea18
layout: provider
modified: '2026-11-25'
name: Stylelock
nav: Providers
network: true
overview: 'Stylelock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Branding, Design, and Automation.


  Stylelock''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stylelock Domain Security
  slug: stylelock-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stylelock-dev
tags:
- Company
- Artificial Intelligence
- Branding
- Design
- Automation
- Assets
website: https://stylelock.dev/
---
