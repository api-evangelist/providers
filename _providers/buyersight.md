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
  href: https://artifacts.apis.io/buyersight/hosts/buyersight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buyersight-hosts.yml
- group: other
  href: https://artifacts.apis.io/buyersight/vendors/buyersight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buyersight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.buyersight.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.buyersight.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://buyersight.io/price-in-sales-process/
- group: company
  title: ''
  type: Blog
  url: https://buyersight.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buyersight
- group: auth
  href: https://artifacts.apis.io/buyersight/security/buyersight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buyersight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buyersight.io
- group: commercial
  href: https://artifacts.apis.io/buyersight/terms/buyersight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buyersight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buyersight/privacy/buyersight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buyersight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buyersight/eligibility/buyersight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buyersight-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/buyersight/data-license/buyersight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buyersight-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://buyersight.io
  - status: 403
    url: https://equityzen.com/company/buyersight
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: BuyerSight provides an AI‑augmented outbound sales pipeline platform that combines automated prospecting, email deliverability management, and human sales expertise. It helps B2B companies increase qualified meetings, improve conversion rates, and reduce customer acquisition costs through AI‑driven recommendations and managed email infrastructure.
image: http://buyersight.io/wp-content/uploads/2025/05/Group-1686555974-1.svg
layout: provider
modified: '2026-10-06'
name: Buyersight
nav: Providers
network: true
overview: 'Buyersight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Artificial Intelligence, Outbound, B2B, and Marketing.


  Buyersight''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buyersight/buyersight-2026-11-03T122827.png
security:
- kind: domain-security
  name: Buyersight Domain Security
  slug: buyersight-domain-security
  summary_line: TLSv1.3
slug: buyersight
tags:
- Sales
- Artificial Intelligence
- Outbound
- B2B
- Marketing
website: https://buyersight.io
---
