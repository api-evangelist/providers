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
- description: Netlight Consulting provides consulting services and does not expose a public API.
  name: Netlight Consulting API
  slug: netlight-consulting-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/netlight-consulting/llms/netlight-consulting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netlight-consulting-llms.txt
- group: other
  href: https://artifacts.apis.io/netlight-consulting/hosts/netlight-consulting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netlight-consulting-hosts.yml
- group: other
  href: https://artifacts.apis.io/netlight-consulting/vendors/netlight-consulting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netlight-consulting-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.netlight.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netlight
- group: auth
  href: https://artifacts.apis.io/netlight-consulting/security/netlight-consulting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netlight-consulting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netlight.com
coverage:
  checked: '2026-12-17'
  detail: Netlight Consulting provides consulting services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.netlight.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Netlight Consulting AB is a Swedish consultancy specializing in digital transformation, technology strategy, and implementation services. Since 1999, they help leading companies succeed in the digital landscape by offering advice, architecture, development, and operational support across cloud, data, and emerging technologies. Their expertise spans sectors such as finance, telecom, and public services, delivering end‑to‑end solutions that create future‑ready businesses.
image: https://www.netlight.com/netlightLogo.svg
layout: provider
modified: '2026-12-16'
name: Netlight Consulting
nav: Providers
network: true
overview: Netlight Consulting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Digital Transformation, Technology Strategy, Cloud Services, and Sweden.
random_paper: 2
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 7.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 7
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
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netlight Consulting Domain Security
  slug: netlight-consulting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netlight-consulting
tags:
- Consulting
- Digital Transformation
- Technology Strategy
- Cloud Services
- Sweden
website: https://www.netlight.com
---
