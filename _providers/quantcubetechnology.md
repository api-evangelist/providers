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
- description: QuantCube Technology provides real-time macroeconomic insights via their platform offering nowcasting and forecasting tools.
  name: QuantCube API
  slug: quantcube-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/quantcubetechnology/hosts/quantcubetechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quantcubetechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantcubetechnology/vendors/quantcubetechnology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quantcubetechnology-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dashboard.quant-cube.com/api/legal/terms-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quant-cube.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/quantcubetechnology/security/quantcubetechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantcubetechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quant-cube.com
coverage:
  checked: '2026-12-24'
  detail: Home page renders a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.quant-cube.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: QuantCube Technology provides real-time macroeconomic insights using AI and alternative data. Their platform offers nowcasting and forecasting tools for finance, government, and corporate clients, delivering unique market intelligence to inform decisions. Leveraging advanced economic data, QuantCube enables users to monitor economic indicators, analyze trends, and access actionable insights across global economies.
image: http://static1.squarespace.com/static/60da009362e657151d140c70/t/6a9ac2ff6b14c97fff609eb2/1788527359113/QuantCube+Technology+logo+RB+2k.png?format=1500w
layout: provider
modified: '2026-12-20'
name: Quantcubetechnology
nav: Providers
network: true
overview: Quantcubetechnology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Macroeconomics, Data Analytics, and Finance.
random_paper: 12
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantcubetechnology Domain Security
  slug: quantcubetechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quantcubetechnology
tags:
- Company
- Artificial Intelligence
- Macroeconomics
- Data Analytics
- Finance
website: https://quant-cube.com
---
