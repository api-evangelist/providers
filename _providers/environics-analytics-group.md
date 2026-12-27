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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference listed on the developer portal but no machine-readable contract discovered.
  name: Environics Analytics API
  slug: environics-analytics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/environics-analytics-group/well-known/environics-analytics-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/environics-analytics-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/environics-analytics-group/hosts/environics-analytics-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/environics-analytics-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/environics-analytics-group/vendors/environics-analytics-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/environics-analytics-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://environicsanalytics.com/industries/media
- group: other
  title: ''
  type: Leadership
  url: https://environicsanalytics.com/about/team
- group: auth
  href: https://artifacts.apis.io/environics-analytics-group/security/environics-analytics-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/environics-analytics-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://environicsanalytics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.environicsanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://environicsanalytics.com/docs/default-source/webinars/environics-analytics-first-party-data-new-approaches-to-drive-revenue-and-roi-060524330552abec3d4410a4af6d2d4aa17941.pdf?sfvrsn=d6f05443_1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://environicsanalytics.com/footer/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://environicsanalytics.com/footer/privacy
- group: build
  title: ''
  type: Postman
  url: https://documenter.gw.postman.com/api/collections/17783045/2s93sZ5tp4?segregateAuth=true&versionTag=latest
- group: commercial
  href: https://artifacts.apis.io/environics-analytics-group/terms/environics-analytics-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/environics-analytics-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/environics-analytics-group/privacy/environics-analytics-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/environics-analytics-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/environics-analytics-group/eligibility/environics-analytics-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/environics-analytics-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/environics-analytics-group/ai-preferences/environics-analytics-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/environics-analytics-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/environics-analytics-group/data-license/environics-analytics-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/environics-analytics-group-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Developer portal lists API reference but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 404
    url: https://developers.environicsanalytics.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Environics Analytics Group provides data-driven insights and analytics solutions for businesses, governments, and non‑profits. Their platform offers demographic, consumer behavior, and market segmentation data, enabling clients to make informed decisions. The company focuses on integrating rich data sources with advanced analytics tools to deliver actionable intelligence across various industries.
image: https://environicsanalytics.com/images/default-source/product-pages/logos/ea-logo-socialmedia-2020117f29f5e9112a4424b3f0e205e02ce51e.png?sfvrsn=c4e6bc07_3
layout: provider
modified: '2026-10-26'
name: Environics Analytics Group
nav: Providers
network: true
overview: 'Environics Analytics Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Analytics, Consumer Segmentation, Demographic Data, Market Research, and Analytics Software.


  Environics Analytics Group''s developer surface includes documentation and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/environics-analytics-group/environics-analytics-group-2026-11-03T131546.png
security:
- kind: domain-security
  name: Environics Analytics Group Domain Security
  slug: environics-analytics-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: environics-analytics-group
tags:
- Data Analytics
- Consumer Segmentation
- Demographic Data
- Market Research
- Analytics Software
- Data Collaboration
website: https://environicsanalytics.com/
---
