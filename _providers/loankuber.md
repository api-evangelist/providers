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
- description: Loankuber mortgage lending API (reference page)
  name: Loankuber API
  slug: loankuber-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/loankuber/llms/loankuber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loankuber-llms.txt
- group: other
  href: https://artifacts.apis.io/loankuber/hosts/loankuber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loankuber-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loankuber.com:443/static/v2/files/PrivacyPolicy.pdf
- group: auth
  href: https://artifacts.apis.io/loankuber/security/loankuber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loankuber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loankuber.com
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite documentation page.
  evidence:
  - status: 0
    url: https://api.loankuber.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loankuber provides mortgage lending solutions for low‑income communities and micro‑enterprises in India. The platform offers loan‑against‑property products such as Saral (up to 5 Lacs) and Suvidha (up to 10 Lacs) with tenures up to five‑seven years. It aims to impact over one lakh families, focusing on financial inclusion through data‑driven underwriting and affordable financing.
layout: provider
modified: '2026-12-06'
name: Loankuber
nav: Providers
network: true
overview: Loankuber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Lending, India, and Mortgage.
random_paper: 3
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loankuber/loankuber-2026-12-08T225101.png
security:
- kind: domain-security
  name: Loankuber Domain Security
  slug: loankuber-domain-security
  summary_line: TLSv1.3
slug: loankuber
tags:
- Company
- Finance
- Lending
- India
- Mortgage
website: https://www.loankuber.com
---
