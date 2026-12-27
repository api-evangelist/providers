---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://www.districtcover.com/blog/
- group: auth
  href: https://artifacts.apis.io/district-cover/security/district-cover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/district-cover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://districtcover.com
- group: company
  title: ''
  type: About
  url: https://districtcover.com/about
- group: start
  title: ''
  type: Login
  url: https://districtcover.app.us.insly.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:Help@districtcover.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://districtcover.com/our-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://districtcover.com/our-terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/district-cover
- group: commercial
  href: https://artifacts.apis.io/district-cover/terms/district-cover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/district-cover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/district-cover/privacy/district-cover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/district-cover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/district-cover/eligibility/district-cover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/district-cover-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/district-cover/ai-preferences/district-cover-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/district-cover-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/district-cover/data-license/district-cover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/district-cover-data-license.yml
created: '2026-07-17'
description: District Cover is a commercial insurance managing general agent and surplus-lines broker focused on urban businesses. It underwrites flexible commercial coverage for city-based retailers, restaurants, bakeries, laundromats, dry cleaners, salons, law and medical offices, and multi-location mid-market operators, using block-level risk scoring drawn from crime and fire analytics rather than broad ZIP-code assessments. The platform supports real-time submissions, multi-location quoting, and property-only endorsements, and is distributed to brokers through a licensed producer network operating across multiple U.S. states. District Cover publishes no public API or developer program; broker access is delivered through a hosted Insly portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/district-cover.png
layout: provider
modified: '2026-10-06'
name: District Cover
nav: Providers
network: true
overview: 'District Cover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Insurance, and Underwriting.


  District Cover''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/district-cover/district-cover-2026-07-25T212117.png
security:
- kind: domain-security
  name: District Cover Domain Security
  slug: district-cover-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: district-cover
tags:
- Company
- Insurance
- Insurtech
- Commercial Insurance
- Underwriting
- Risk Management
- Surplus-lines
- Brokerage
website: https://districtcover.com
---
