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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://greenplaces.com/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://greenplaces.com/articles/rss.xml
- group: auth
  href: https://artifacts.apis.io/greenplaces/security/greenplaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenplaces-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/greenplaces/security/greenplaces-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/greenplaces-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://greenplaces.com
- group: start
  title: ''
  type: Login
  url: https://app.greenplaces.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.greenplaces.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenplaces.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenplaces.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/greenplaces/terms/greenplaces-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greenplaces-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greenplaces/privacy/greenplaces-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greenplaces-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greenplaces/compliance/greenplaces-compliance.yml
  title: ''
  type: Attestations
  url: compliance/greenplaces-compliance.yml
- group: other
  href: https://artifacts.apis.io/greenplaces/eligibility/greenplaces-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greenplaces-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greenplaces/ai-preferences/greenplaces-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greenplaces-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/greenplaces/data-license/greenplaces-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greenplaces-data-license.yml
created: '2026-07-17'
description: Greenplaces is a sustainability and ESG reporting platform that pairs software with expert consulting to help companies — especially suppliers responding to enterprise requirements — measure their carbon footprint under the GHG Protocol and complete sustainability framework submissions including CDP, EcoVadis, SBTi, GRI, SASB/ISSB and GRESB. The managed-service platform also supports B Corp certification, CSRD readiness, SOC 2 and AI-governance compliance, and tracking of regulations such as California SB 253 and SB 261. Greenplaces is venture-backed by Felicis and Redpoint Ventures. Added to the API Evangelist network from VC portfolio data; the company publishes a managed product (app.greenplaces.com) but no public developer API, SDK, or documentation surface at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenplaces.png
layout: provider
modified: '2026-10-06'
name: Greenplaces
nav: Providers
network: true
overview: 'Greenplaces is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, ESG, Carbon Accounting, and Carbon Footprint.


  Greenplaces'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenplaces/greenplaces-2026-07-25T220317.png
security:
- kind: domain-security
  name: Greenplaces Domain Security
  slug: greenplaces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Greenplaces Trust Center
  slug: greenplaces-trust-center
  summary_line: trust center published
slug: greenplaces
tags:
- Company
- Sustainability
- ESG
- Carbon Accounting
- Carbon Footprint
- GHG Protocol
- Compliance
- Reporting
- Regulatory
website: https://greenplaces.com
---
