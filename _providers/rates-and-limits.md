---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyless, unauthenticated REST-style JSON API serving US tax, payroll, benefits, and wage figures with bundled provenance. Includes a self-describing catalog (index.json) and a bulk current-figures end
  name: Rates and Limits JSON API
  slug: rates-and-limits-json-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/rates-and-limits/plans/rates-and-limits-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rates-and-limits-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rates-and-limits/rate-limits/rates-and-limits-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rates-and-limits-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://ratesandlimits.com/
- group: auth
  href: https://artifacts.apis.io/rates-and-limits/security/rates-and-limits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rates-and-limits-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rates-and-limits/terms/rates-and-limits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rates-and-limits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rates-and-limits/privacy/rates-and-limits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rates-and-limits-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/rates-and-limits/data-license/rates-and-limits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rates-and-limits-data-license.yml
created: '2026-09-14'
description: 'A free, keyless open-data publisher exposing US federal and state tax, payroll, benefits, and wage figures as JSON. Every figure ships bundled with provenance: the exact quoted sentence from the governing government document, byte offsets, sha256-stamped source snapshots, and last-verified dates.'
layout: provider
mcp_servers:
- description: 'No official MCP server exists. This is a DERIVED candidate tool list mapped from the five documented, keyless JSON endpoints, offered as a shape a server could take. No endpoint URL is asserted as an '
  name: Rates and Limits MCP Server
  slug: rates-and-limits-mcp-yml
modified: '2026-09-14'
name: Rates and Limits
nav: Providers
network: true
overview: Rates and Limits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Payroll, Benefits, IRS, and Minimum Wage.
plans:
- name: Rates and Limits Plans Pricing
  plan_count: 0
  slug: rates-and-limits-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rates and Limits Rate Limits
  slug: rates-and-limits-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 13.3
      score: 16.3
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rates-and-limits/rates-and-limits-2026-10-11T113129.png
security:
- kind: authentication
  name: Rates and Limits Authentication
  slug: rates-and-limits-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Rates and Limits Domain Security
  slug: rates-and-limits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rates-and-limits
tags:
- Tax
- Payroll
- Benefits
- IRS
- Minimum Wage
- Open Data
- Government
- Compliance
- Fintech
- Human Resources
- Reference Data
- JSON
- llms.txt
website: https://ratesandlimits.com/
---
