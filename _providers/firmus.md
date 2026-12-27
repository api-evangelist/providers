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
- description: API information not publicly documented; no machine-readable contract found.
  name: Firmus API
  slug: firmus-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/firmus/llms/firmus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firmus-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/firmus/hosts/firmus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmus-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmus/vendors/firmus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firmus/security/firmus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firmus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firmus/security/firmus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmus.ai
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract is publicly accessible despite the presence of a developer‑facing site.
  evidence:
  - status: 404
    url: https://firmus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Firmus Electronics provides smart home, security camera, networking, and automation solutions for residential and commercial customers in the New Jersey, New York, and Pennsylvania regions. Since 2004, the company designs, installs, and services integrated electronic systems, including video surveillance, access control, intercoms, audio‑visual entertainment, and lighting automation. Their focus is on simplifying complex technology, offering AI‑enhanced monitoring, and delivering reliable, maintainable installations that meet client budgets and timelines.
image: https://summit-gem-storm-fire.grok.me/og.jpg
layout: provider
modified: '2026-12-01'
name: Firmus
nav: Providers
network: true
overview: Firmus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Security, Automation, and Electronics.
random_paper: 22
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Firmus Domain Security
  slug: firmus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firmus Vulnerability Disclosure
  slug: firmus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: firmus
tags:
- Company
- Smart Home
- Security
- Automation
- Electronics
website: https://firmus.ai
---
