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
    agent_card: conformant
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Skopia is a drawing and layout engine API providing document model operations, limits, and typed refusal codes.
  name: Skopia API
  slug: skopia-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/datatreehaus-com/security/datatreehaus-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/datatreehaus-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/datatreehaus-com/llms/datatreehaus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datatreehaus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/datatreehaus-com/a2a/datatreehaus-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/datatreehaus-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/datatreehaus-com/well-known/datatreehaus-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datatreehaus-com-security.txt
- group: agent
  href: https://artifacts.apis.io/datatreehaus-com/well-known/datatreehaus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datatreehaus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/datatreehaus-com/hosts/datatreehaus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datatreehaus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/datatreehaus-com/vendors/datatreehaus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datatreehaus-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datatreehaus-com/security/datatreehaus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datatreehaus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datatreehaus-com/security/datatreehaus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datatreehaus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datatreehaus.com/
coverage:
  checked: '2026-11-05'
  detail: The API reference page is HTML with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://skopia.datatreehaus.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: 'Datatreehaus is a small UK software studio that designs and builds web applications, booking systems and remote Model Context Protocol (MCP) servers. It offers two main products: Skopia, a drawing and layout engine with a live free MCP server at https://skopia.datatreehaus.com, and Thezi, a table booking system for independent restaurants at https://thezi.app. All services are API‑first, with typed errors and idempotent operations, ensuring software can operate them as well as people can. Contact: hello@datatreehaus.com.'
image: https://datatreehaus.com/icon-512.png
layout: provider
modified: '2026-11-05'
name: Datatreehaus
nav: Providers
network: true
overview: Datatreehaus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Studio, API-First, MCP, United Kingdom, and Web Applications.
random_paper: 39
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datatreehaus Domain Security
  slug: datatreehaus-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Datatreehaus Vulnerability Disclosure
  slug: datatreehaus-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: datatreehaus-com
tags:
- Software Studio
- API-First
- MCP
- United Kingdom
- Web Applications
website: https://datatreehaus.com/
---
