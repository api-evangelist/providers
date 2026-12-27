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
  href: https://artifacts.apis.io/flat-mx/llms/flat-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flat-mx-llms.txt
- group: other
  href: https://artifacts.apis.io/flat-mx/hosts/flat-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flat-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/flat-mx/vendors/flat-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flat-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flat-mx/security/flat-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flat-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flat.mx/
- group: company
  title: ''
  type: Blog
  url: https://flat.mx/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flat.mx/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flat.mx/terms-of-service
coverage:
  checked: '2026-12-16'
  detail: Flat.mx provides mortgage loan services and does not expose a public API surface.
  evidence:
  - status: 200
    url: https://www.flat.mx/
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Flat.mx is a Mexican financial institution offering mortgage loans tailored for foreigners seeking property in Mexico. The platform provides bilingual support, transparent pricing, and a streamlined approval process, helping clients secure financing in Mexican pesos. With a focus on compliance and customer satisfaction, Flat.mx assists users from quote through closing, leveraging experienced advisors and notaries to ensure legal certainty and a smooth home‑buying experience.
image: https://flat.mx/og-image.png
layout: provider
modified: '2026-12-16'
name: Flat.mx
nav: Providers
network: true
overview: 'Flat.mx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Finance, Real Estate, and Mexico.


  Flat.mx''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flat.mx Domain Security
  slug: flat-mx-domain-security
  summary_line: TLSv1.3
slug: flat-mx
tags:
- Company
- Mortgage
- Finance
- Real Estate
- Mexico
website: https://www.flat.mx/
---
