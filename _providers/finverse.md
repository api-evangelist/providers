---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Retrieve real-time financial account information with user consent from over 40 Asian banks. Returns key financial data including real-time account balances, transaction and balance history for up to '
  name: Finverse Bank Data API
  slug: bank-data-api
- description: Automate bank payment collection in Hong Kong and Singapore. Enable customers to pay directly from their bank accounts, cutting transaction fees by up to 85%. Supports payment links, mandates, and dir
  name: Finverse Collect API
  slug: payments-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/finverse/plans/finverse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finverse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finverse/rate-limits/finverse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finverse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finverse/finops/finverse-finops.yml
  title: ''
  type: FinOps
  url: finops/finverse-finops.yml
- group: auth
  href: https://artifacts.apis.io/finverse/security/finverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finverse-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finversetech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finverse
- group: company
  title: ''
  type: Website
  url: https://www.finverse.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finverse.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.finverse.com
- group: operate
  title: ''
  type: Support Email
  url: mailto:support@finverse.com
- group: other
  title: ''
  type: Payment Links
  url: https://www.finverse.com/payment-links
- group: company
  title: ''
  type: Blog
  url: https://www.finverse.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/finversetech/ai
created: '2026-03-26'
description: Finverse is a unified open finance API platform providing aggregated access to banking data, payments, and financial services across Asia-Pacific. Often described as the Plaid for Asia, it connects to over 40 banks across Hong Kong, Singapore, Philippines, Vietnam, and other Southeast Asian markets.
finops:
- has_sources: false
  method: generated
  name: Finverse Finops
  primary_unit: request
  service_category: API
  slug: finverse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finverse.png
layout: provider
modified: '2026-04-28'
name: Finverse
nav: Providers
network: true
overview: 'Finverse is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Aggregation, Asia Pacific, Financial Data, Open Banking, and Open Finance.


  Finverse''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Finverse Plans Pricing
  plan_count: 3
  slug: finverse-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Finverse Rate Limits
  slug: finverse-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finverse/finverse-2026-06-20T181225.png
security:
- kind: domain-security
  name: Finverse Domain Security
  slug: finverse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: finverse
tags:
- API Aggregation
- Asia Pacific
- Financial Data
- Open Banking
- Open Finance
- Payments
- Unified API
website: https://www.finverse.com
---
