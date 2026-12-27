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
- group: company
  title: ''
  type: Website
  url: https://www.industriousoffice.com/
- group: company
  title: ''
  type: Blog
  url: https://www.industriousoffice.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.industriousoffice.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://portal.industriousoffice.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.industriousoffice.com/site-portal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.industriousoffice.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/industrious/security/industrious-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/industrious-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/industrious/terms/industrious-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/industrious-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/industrious/privacy/industrious-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/industrious-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/industrious/eligibility/industrious-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/industrious-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/industrious/data-license/industrious-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/industrious-data-license.yml
created: '2026-07-17'
description: Industrious is a global flexible workspace provider operating private offices, dedicated and open coworking memberships, and on-demand meeting rooms across hundreds of locations worldwide. Members manage access, bookings, and workspace services through the Industrious member portal and iOS/Android mobile apps. The company was surfaced as a portfolio company of Fifth Wall and added to the API Evangelist network. As of this enrichment pass Industrious publishes a consumer/member web and mobile experience but no public developer API, developer portal, SDKs, or API documentation; this profile therefore captures company identity and domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/industrious.png
layout: provider
modified: '2026-07-19'
name: Industrious
nav: Providers
network: true
overview: 'Industrious is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flex Office, Co-Working, Workspace, and Commercial Real Estate.


  Industrious'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/industrious/industrious-2026-07-25T222343.png
security:
- kind: domain-security
  name: Industrious Domain Security
  slug: industrious-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: industrious
tags:
- Company
- Flex Office
- Co-Working
- Workspace
- Commercial Real Estate
- Office Space
website: https://www.industriousoffice.com/
---
