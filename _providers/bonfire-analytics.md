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
- group: agent
  href: https://artifacts.apis.io/bonfire-analytics/llms/bonfire-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bonfire-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/bonfire-analytics/hosts/bonfire-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bonfire-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/bonfire-analytics/vendors/bonfire-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bonfire-analytics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bonfireanalytics.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bonfireanalytics.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.bonfireanalytics.com/blog
- group: auth
  href: https://artifacts.apis.io/bonfire-analytics/security/bonfire-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonfire-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bonfireanalytics.com/
- group: commercial
  href: https://artifacts.apis.io/bonfire-analytics/terms/bonfire-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonfire-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonfire-analytics/privacy/bonfire-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonfire-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bonfire-analytics/eligibility/bonfire-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonfire-analytics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bonfire-analytics/data-license/bonfire-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonfire-analytics-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Bonfire Analytics provides sales intelligence solutions for the healthcare sector, helping commercial leaders and business development teams identify target markets, optimize referral pathways, and evaluate market share. Their platform offers deep provider and organization insights, market segmentation, and referral intelligence to drive growth and improve outreach strategies across the health ecosystem.
image: https://cdn.prod.website-files.com/68afcc1247d4ac2e7cc42fb7/68c298a3cb47ae57b0977688_Open%20Graph%20%5BHome%20Page%5D.webp
layout: provider
modified: '2026-10-02'
name: Bonfire Analytics
nav: Providers
network: true
overview: 'Bonfire Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Sales Intelligence, B2B, Data Analytics, and Company.


  Bonfire Analytics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonfire-analytics/bonfire-analytics-2026-11-03T122207.png
security:
- kind: domain-security
  name: Bonfire Analytics Domain Security
  slug: bonfire-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bonfire-analytics
tags:
- Healthcare
- Sales Intelligence
- B2B
- Data Analytics
- Company
website: https://www.bonfireanalytics.com/
---
