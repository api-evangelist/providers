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
- group: auth
  href: https://artifacts.apis.io/transfs/security/transfs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feefighters.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feefighters.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feefighters.com/terms
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/transparent-financial-services
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Feefighters
created: '2026-07-17'
description: TransFS (Transparent Financial Services, LLC) is the Chicago fintech that operated FeeFighters, a marketplace helping small and medium-sized businesses compare credit-card processors and reduce merchant-account fees. It also built the Samurai payment gateway, a developer-facing API for tokenizing cards and processing payments. FeeFighters was acquired by Groupon in March 2012 and folded into Groupon Payments / the Merchant Operating System, after which the Samurai gateway API was retired. The feefighters.com domain today operates as a credit-card fee-negotiation and chargeback-management consultancy under the FeeFighters name, promising fee reductions without switching processors; it publishes no public API, developer portal, or machine-readable API definition.
image: https://feefighters.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: TransFS
nav: Providers
network: true
overview: TransFS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Merchant Services, and Credit Card Processing.
random_paper: 9
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transfs/transfs-2026-09-02T164126.png
security:
- kind: domain-security
  name: TransFS Domain Security
  slug: transfs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transfs
tags:
- Company
- Payments
- Fintech
- Merchant Services
- Credit Card Processing
- Payment Gateway
- Chargebacks
- Financial Services
website: https://feefighters.com
---
