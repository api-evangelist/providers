---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Guusto Agentic Access
  operation_count: 8
  slug: guusto-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Retrieve available reward budget balances.
  name: Guusto Account Budget API
  slug: guusto-account-budget-api
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Order digital gifts and track order status.
  name: Guusto Order Gift API
  slug: guusto-order-gift-api
- baseURL: https://api.guusto.com/api/v1
  baseurl_source: declared
  description: Recognition activity and manager-insight reports.
  name: Guusto Reports API
  slug: guusto-reports-api
artifact_total: 15
collections:
- collection_type: open
  name: Guusto Gifts Account Budget API
  slug: open-guusto-account-budget-api
- collection_type: open
  name: Guusto Gifts Account Budget Order Gift API
  slug: open-guusto-order-gift-api
- collection_type: open
  name: Guusto Gifts Account Budget Reports API
  slug: open-guusto-reports-api
- collection_type: open
  name: Guusto Gifts API
  slug: open-guusto
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.guusto.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/guusto/agentic-access/guusto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guusto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/guusto/security/guusto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guusto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guusto/security/guusto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guusto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/guusto/authentication/guusto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guusto-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/guusto
- group: company
  title: ''
  type: Website
  url: https://guusto.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guusto.com/
- group: commercial
  href: https://artifacts.apis.io/guusto/plans/guusto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guusto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/guusto/rate-limits/guusto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guusto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guusto/finops/guusto-finops.yml
  title: ''
  type: FinOps
  url: finops/guusto-finops.yml
created: '2026-07-10'
description: Guusto is an employee recognition and rewards platform that lets teams send digital gifts, run peer-to-peer and top-down recognition programs, and redeem rewards with 60,000+ merchant locations, prepaid Mastercard, and charitable donations. Guusto exposes a REST Gifts API - available on the Premium plan - for programmatically ordering gifts, tracking order status, retrieving workspace and member reward budgets, and pulling recognition activity and manager insight reports. Requests are authenticated with a Bearer API token plus an X-Workspace-id header against production (api.guusto.com) or a demo test environment (api-demo.guusto.io).
finops:
- has_sources: true
  method: generated
  name: Guusto Finops
  primary_unit: ''
  service_category: Human Resources and Recognition
  slug: guusto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guusto.png
layout: provider
modified: '2026-10-06'
name: Guusto
nav: Providers
network: true
overview: 'Guusto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account Budget API, Order Gift API, and Reports API. Tagged areas include Employee Recognition, Rewards, Gifting, Gift Cards, and Human Resources.


  The Guusto catalog on APIs.io includes 1 Spectral governance ruleset.


  Guusto''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Guusto Plans Pricing
  plan_count: 4
  slug: guusto-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Guusto Rate Limits
  slug: guusto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Guusto API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: guusto-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guusto/guusto-2026-07-25T220443.png
security:
- kind: authentication
  name: Guusto Authentication
  slug: guusto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Guusto Domain Security
  slug: guusto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Guusto Trust Center
  slug: guusto-trust-center
  summary_line: SOC 2, PCI DSS
slug: guusto
tags:
- Employee Recognition
- Rewards
- Gifting
- Gift Cards
- Human Resources
- Rewards and Recognition
- Loyalty & Incentives
website: https://guusto.com
---
