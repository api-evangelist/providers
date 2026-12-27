---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Revelator Agentic Access
  operation_count: 32
  slug: revelator-agentic-access
  summary_line: 32 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Partner account signup, login, switching, and permissions.
  name: Revelator Account API
  slug: revelator-account-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Rights contracts and payee management.
  name: Revelator Accounting API
  slug: revelator-accounting-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Revenue, consumption, engagement, playlist, and artificial-streaming analytics.
  name: Revelator Analytics API
  slug: revelator-analytics-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Release validation, distribution options, queueing, status, takedown.
  name: Revelator Distribution API
  slug: revelator-distribution-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Payment-provider (Tipalti) integration.
  name: Revelator Integrations API
  slug: revelator-integrations-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Common reference/lookup data.
  name: Revelator Lookup API
  slug: revelator-lookup-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Financial sale reports and user statements.
  name: Revelator Revenue API
  slug: revelator-revenue-api
- baseURL: https://api.revelator.com
  baseurl_source: declared
  description: Minting and retrieving ERC1155 royalty tokens.
  name: Revelator Royalty Tokens API
  slug: revelator-royalty-tokens-api
artifact_total: 24
collections:
- collection_type: open
  name: Revelator Account API
  slug: open-revelator-account-api
- collection_type: open
  name: Revelator Account Accounting API
  slug: open-revelator-accounting-api
- collection_type: open
  name: Revelator Account Analytics API
  slug: open-revelator-analytics-api
- collection_type: open
  name: Revelator Account Distribution API
  slug: open-revelator-distribution-api
- collection_type: open
  name: Revelator Account Integrations API
  slug: open-revelator-integrations-api
- collection_type: open
  name: Revelator Account Lookup API
  slug: open-revelator-lookup-api
- collection_type: open
  name: Revelator Account Revenue API
  slug: open-revelator-revenue-api
- collection_type: open
  name: Revelator Account Royalty Tokens API
  slug: open-revelator-royalty-tokens-api
- collection_type: open
  name: Revelator API
  slug: open-revelator
common:
- group: other
  href: https://artifacts.apis.io/revelator/capabilities/revelator-capability-edges.yml
  title: Revelator Business Capability Map
  type: CapabilityMap
  url: capabilities/revelator-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revelator/agentic-access/revelator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revelator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/revelator/security/revelator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revelator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/revelator/authentication/revelator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revelator-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revelator
- group: company
  title: ''
  type: Website
  url: https://www.revelator.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.revelator.com
- group: commercial
  href: https://artifacts.apis.io/revelator/plans/revelator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revelator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/revelator/rate-limits/revelator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revelator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/revelator/finops/revelator-finops.yml
  title: ''
  type: FinOps
  url: finops/revelator-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.revelator.com/blog
created: '2026-06-21'
description: Revelator is a music distribution and rights, royalties, and payments infrastructure platform for labels, distributors, and music businesses. Its REST API exposes the digital supply chain - distribution, catalog, analytics and trends, royalty accounting, and payments - behind a single OAuth2 Bearer-token interface using a child-account model.
finops:
- has_sources: true
  method: generated
  name: Revelator Finops
  primary_unit: ''
  service_category: Media and Entertainment
  slug: revelator-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revelator.png
layout: provider
modified: '2026-06-21'
name: Revelator
nav: Providers
network: true
overview: 'Revelator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Accounting API, Analytics API, and 5 more. Tagged areas include Music, Distribution, Rights, Royalties, and Payments.


  The Revelator catalog on APIs.io includes 1 Spectral governance ruleset.


  Revelator''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Revelator Plans Pricing
  plan_count: 4
  slug: revelator-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Revelator Rate Limits
  slug: revelator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Revelator API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: revelator-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.5
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/revelator/revelator-2026-09-02T153702.png
security:
- kind: authentication
  name: Revelator Authentication
  slug: revelator-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Revelator Domain Security
  slug: revelator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revelator
tags:
- Music
- Distribution
- Rights
- Royalties
- Payments
- Analytics
website: https://www.revelator.com
---
