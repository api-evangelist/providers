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
- group: agent
  href: https://artifacts.apis.io/manda-bz/llms/manda-bz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manda-bz-llms.txt
- group: other
  href: https://artifacts.apis.io/manda-bz/hosts/manda-bz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manda-bz-hosts.yml
- group: other
  href: https://artifacts.apis.io/manda-bz/vendors/manda-bz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manda-bz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/manda-bz/security/manda-bz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manda-bz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manda.bz/
- group: docs
  title: ''
  type: Documentation
  url: https://manda.bz/manual
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manda.bz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manda.bz/
- group: start
  title: ''
  type: GettingStarted
  url: https://manda.bz/lp/sell
coverage:
  checked: '2026-11-17'
  detail: The documentation page https://check.manda.bz/api-docs returns HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://check.manda.bz/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MANDA Inc. operates a Japanese M&A search engine offering free access to over 19,000 M&A listings across 18 industries nationwide. The platform provides AI tools, advisory services, and a free marketplace for buyers and sellers, emphasizing zero conflict of interest and dedicated single‑side FA advisory. It also offers compliance checks, AI‑driven deal tools, and a comprehensive information portal with news, regulations, and resources for M&A professionals.
image: https://manda.bz/og-image.png
layout: provider
modified: '2026-11-17'
name: MANDA Inc.
nav: Providers
network: true
overview: 'MANDA Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include M&A, Marketplace, AI Tools, Advisory, and Japan.


  MANDA Inc.''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MANDA Inc. Domain Security
  slug: manda-bz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manda-bz
tags:
- M&A
- Marketplace
- AI Tools
- Advisory
- Japan
website: https://manda.bz/
---
