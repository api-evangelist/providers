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
- description: API for Borong's B2B marketplace platform. Documentation references are limited and no machine‑readable spec was found.
  name: Borong Marketplace API
  slug: borong-marketplace-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/borong/llms/borong-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/borong-llms.txt
- group: other
  href: https://artifacts.apis.io/borong/hosts/borong-hosts.yml
  title: ''
  type: Hosts
  url: hosts/borong-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.borong.com/trust-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.borong.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.borong.com/company/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.borong.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.borong.com/blog/
- group: auth
  href: https://artifacts.apis.io/borong/security/borong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/borong-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.borong.com/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's API or docs hosts.
  evidence:
  - status: unreachable
    url: https://api.borong.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: Borong is a neutral B2B eProcurement platform based in Malaysia that connects enterprises, government agencies, and SMEs with vetted wholesale suppliers. It offers modules for procurement, marketplace, trade financing, AI‑powered price benchmarking, and ERP integrations, providing end‑to‑end digital purchasing workflows, spend analytics, and compliance features.
image: https://www.borong.com/images/og-default.jpg
layout: provider
modified: '2026-12-11'
name: Borong
nav: Providers
network: true
overview: 'Borong is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Marketplace, B2B, Software-as-a-Service, and Finance.


  Borong''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Borong Domain Security
  slug: borong-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: borong
tags:
- Procurement
- Marketplace
- B2B
- Software-as-a-Service
- Finance
website: https://www.borong.com/
---
