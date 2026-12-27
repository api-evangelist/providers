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
  href: https://artifacts.apis.io/second-measure/hosts/second-measure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/second-measure-hosts.yml
- group: other
  href: https://artifacts.apis.io/second-measure/vendors/second-measure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/second-measure-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://secondmeasure.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/secondmeasure
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: company
  title: ''
  type: Website
  url: https://secondmeasure.com/
- group: company
  title: ''
  type: Blog
  url: https://secondmeasure.com/datapoints/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secondmeasure.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secondmeasure.com/tos/
- group: auth
  href: https://artifacts.apis.io/second-measure/security/second-measure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-measure-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/second-measure/well-known/second-measure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/second-measure-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/second-measure/terms/second-measure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/second-measure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/second-measure/privacy/second-measure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/second-measure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/second-measure/eligibility/second-measure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/second-measure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/second-measure/ai-preferences/second-measure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/second-measure-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/second-measure/data-license/second-measure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/second-measure-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: secondmeasure.com publishes no developer docs or spec; data access is sold through Bloomberg Terminal and data feeds via a Bloomberg enterprise-catalog demo-request form, and api.secondmeasure.com does not resolve.
  evidence:
  - status: 200
    url: https://secondmeasure.com/
  - status: 404
    url: https://secondmeasure.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Bloomberg Second Measure provides alternative data analytics for investors, turning billions of anonymized U.S. consumer card-transaction purchases into daily insights on the performance of thousands of public and private companies and brands. It is a Bloomberg product delivered primarily through the Bloomberg Terminal (ALTD and ECAN commands) and via aggregated and transaction-level data feeds, with 2-, 3-, and 7-day delivery lags that support intra-quarter earnings forecasting and investment monitoring. Second Measure was founded as a Bessemer Venture Partners portfolio company and acquired by Bloomberg in 2020. As of this enrichment pass the company exposes no public developer API, developer portal, or machine-readable API specification; access is gated through Bloomberg data products rather than a self-serve web API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/second-measure.png
layout: provider
modified: '2026-11-25'
name: Second Measure
nav: Providers
network: true
overview: 'Second Measure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Alternative Data, Analytics, and Consumer Insights.


  Second Measure''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/second-measure/second-measure-2026-09-02T154658.png
security:
- kind: domain-security
  name: Second Measure Domain Security
  slug: second-measure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: second-measure
tags:
- Company
- Cloud
- Alternative Data
- Analytics
- Consumer Insights
- Financial Data
- Transaction Data
- Bloomberg
website: https://secondmeasure.com/
---
