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
  href: https://artifacts.apis.io/ceicdata/hosts/ceicdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ceicdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/ceicdata/vendors/ceicdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ceicdata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://isimarkets.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://insights.ceicdata.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isimarkets.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://isimarkets.com/news/
- group: auth
  href: https://artifacts.apis.io/ceicdata/security/ceicdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceicdata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isimarkets.com/ceic/
- group: other
  href: https://artifacts.apis.io/ceicdata/privacy/ceicdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ceicdata-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: The CEIC Data website provides HTML documentation but no public OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://www.ceicdata.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: CEIC Data provides global macroeconomic data and analytics, offering deep emerging markets company and industry intelligence. Their platform powers strategic, risk, and investment decisions with high‑quality data, supporting cash investment decisions, peer performance benchmarking, and insights into investor sentiment across global markets. The service includes comprehensive coverage of emerging markets, high‑yield, special situations, and distressed debt, delivering alpha‑generating intelligence for fund managers and analysts.
image: https://isimarkets.com/wp-content/uploads/CEIC-Trusted.webp
layout: provider
modified: '2026-11-04'
name: CEIC Data
nav: Providers
network: true
overview: CEIC Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Macroeconomics, Analytics, and Finance.
random_paper: 14
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CEIC Data Domain Security
  slug: ceicdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ceicdata
tags:
- Company
- Data
- Macroeconomics
- Analytics
- Finance
website: https://isimarkets.com/ceic/
---
