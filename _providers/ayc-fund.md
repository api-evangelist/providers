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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented; attempts to fetch OpenAPI spec returned 404.
  name: AYC Fund API
  slug: ayc-fund-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ayc-fund/llms/ayc-fund-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ayc-fund-llms.txt
- group: other
  href: https://artifacts.apis.io/ayc-fund/hosts/ayc-fund-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ayc-fund-hosts.yml
- group: other
  href: https://artifacts.apis.io/ayc-fund/vendors/ayc-fund-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ayc-fund-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.AYCFund.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.AYCFund.com/privacy
- group: auth
  href: https://artifacts.apis.io/ayc-fund/security/ayc-fund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayc-fund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.AYCFund.com/
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec endpoints on api.aycfund.com returned 404, and no other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.aycfund.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: AYC Fund is a YC‑backed AI quantitative trading firm that runs a private systematic digital‑asset investment program for qualified clients. Leveraging machine‑learning research and quantitative signal models, the fund executes fully automated strategies to generate returns. The company emphasizes rigorous risk management, continuous operator oversight, and compliance with regulatory standards, offering a dedicated investment vehicle for sophisticated investors.
layout: provider
modified: '2026-12-10'
name: AYC Fund
nav: Providers
network: true
overview: AYC Fund is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Quantitative Trading, Digital Assets, and YC-backed.
random_paper: 31
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AYC Fund Domain Security
  slug: ayc-fund-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ayc-fund
tags:
- Company
- Artificial Intelligence
- Quantitative Trading
- Digital Assets
- YC-backed
website: https://www.AYCFund.com/
---
