---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sphere Agentic Access
  operation_count: 4
  slug: sphere-tax-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://server.getsphere.com
  baseurl_source: declared
  description: The Tax Calculation API from Sphere — 1 operation(s) for tax calculation.
  name: Sphere Tax Calculation API
  slug: sphere-tax-tax-calculation-api
- baseURL: https://server.getsphere.com
  baseurl_source: declared
  description: The Transactions Export API from Sphere — 3 operation(s) for transactions export.
  name: Sphere Transactions Export API
  slug: sphere-tax-transactions-export-api
artifact_total: 12
collections:
- collection_type: open
  name: Sphere Tax Tax Calculation API
  slug: open-sphere-tax-tax-calculation-api
- collection_type: open
  name: Sphere Tax Tax Calculation Transactions Export API
  slug: open-sphere-tax-transactions-export-api
- collection_type: open
  name: Sphere Tax API
  slug: open-sphere-tax
common:
- group: other
  href: https://artifacts.apis.io/sphere-tax/capabilities/sphere-tax-capability-edges.yml
  title: Sphere Business Capability Map
  type: CapabilityMap
  url: capabilities/sphere-tax-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sphere-tax/agentic-access/sphere-tax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sphere-tax-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sphere-tax/security/sphere-tax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphere-tax-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sphere-tax/authentication/sphere-tax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sphere-tax-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getsphere
- group: company
  title: ''
  type: Website
  url: https://www.getsphere.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getsphere.com/
- group: commercial
  href: https://artifacts.apis.io/sphere-tax/plans/sphere-tax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sphere-tax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sphere-tax/rate-limits/sphere-tax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sphere-tax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sphere-tax/finops/sphere-tax-finops.yml
  title: ''
  type: FinOps
  url: finops/sphere-tax-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.getsphere.com/blog
created: '2026-06-21'
description: Sphere is a developer-first global indirect tax compliance platform that automates sales tax, VAT, and GST across nexus monitoring, registration, real-time calculation, and filing/remittance. Its REST API lets billing and checkout flows call the Sphere tax engine to calculate tax on transactions and export transaction data, authenticated with an X-API-KEY header.
finops:
- has_sources: true
  method: generated
  name: Sphere Finops
  primary_unit: ''
  service_category: Tax and Compliance
  slug: sphere-tax-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sphere-tax.png
layout: provider
modified: '2026-06-21'
name: Sphere
nav: Providers
network: true
overview: 'Sphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Tax Calculation API and Transactions Export API. Tagged areas include Tax, Sales Tax, VAT, GST, and Compliance.


  The Sphere catalog on APIs.io includes 1 Spectral governance ruleset.


  Sphere''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Sphere Plans Pricing
  plan_count: 2
  slug: sphere-tax-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Sphere Rate Limits
  slug: sphere-tax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Sphere API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: sphere-tax-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sphere-tax/sphere-tax-2026-09-02T160620.png
security:
- kind: authentication
  name: Sphere Authentication
  slug: sphere-tax-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sphere Domain Security
  slug: sphere-tax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sphere-tax
tags:
- Tax
- Sales Tax
- VAT
- GST
- Compliance
- Fintech
website: https://www.getsphere.com/
---
