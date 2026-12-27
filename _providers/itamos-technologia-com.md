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
  href: https://artifacts.apis.io/itamos-technologia-com/hosts/itamos-technologia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itamos-technologia-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/itamos-technologia-com/security/itamos-technologia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itamos-technologia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itamos-technologia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itamos-technologia.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itamos-technologia.com/terms.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Itamos-technologia
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch OpenAPI specs from expected hosts returned DNS errors.
  evidence:
  - status: dns_error
    url: https://api.itamos-technologia.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Itamos Technologia is a Greek technology company building serious infrastructure on self‑hosted hardware. It offers a free MCP sandbox, AI coding tools, restaurant chatbot, factory floor management, and AI‑powered legal document search. The firm emphasizes data ownership, European‑based servers, and open‑source engineering expertise, serving global customers from its base in Trikala, Greece.
image: https://itamos-technologia.com/hero-bg.jpg
layout: provider
modified: '2026-11-12'
name: Itamos Technologia
nav: Providers
network: true
overview: Itamos Technologia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Artificial Intelligence, Infrastructure, Greece, and MCP.
random_paper: 27
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itamos-technologia-com/itamos-technologia-com-2026-12-08T221411.png
security:
- kind: domain-security
  name: Itamos Technologia Domain Security
  slug: itamos-technologia-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: itamos-technologia-com
tags:
- Technology
- Artificial Intelligence
- Infrastructure
- Greece
- MCP
website: https://itamos-technologia.com/
---
