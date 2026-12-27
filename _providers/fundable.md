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
  href: https://artifacts.apis.io/fundable/security/fundable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundable.com
- group: operate
  title: ''
  type: Support
  url: https://help.fundable.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fundable.com
- group: company
  title: ''
  type: Blog
  url: https://www.fundable.com/learn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundable.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundable.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fundable/terms/fundable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fundable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fundable/privacy/fundable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fundable/eligibility/fundable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fundable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fundable/data-license/fundable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fundable-data-license.yml
created: '2026-07-17'
description: Fundable is a software-as-a-service fundraising platform for startups, operated as part of the Startups.com family and surfaced in the API Evangelist network as a portfolio lead of 500 Global. Fundable helps founders start and manage a professional raise to attract accredited investors, providing a secure investor data room, investor browsing and discovery tools, and email outreach templates across Self-Managed and Funding Accelerator Premium tiers. The platform reports more than $700 million in funding commitments across 20,000+ accredited investors. Fundable is not a registered broker-dealer and does not execute securities transactions or offer investment advice. As of this enrichment pass Fundable publishes no public API, developer portal, SDKs, or machine-readable specification, so this profile captures company identity, published policy/support surfaces, and a probed domain-security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundable.png
layout: provider
modified: '2026-07-19'
name: Fundable
nav: Providers
network: true
overview: 'Fundable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fundraising, Startups, Crowdfunding, and Investor.


  Fundable''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundable/fundable-2026-07-25T215304.png
security:
- kind: domain-security
  name: Fundable Domain Security
  slug: fundable-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fundable
tags:
- Company
- Fundraising
- Startups
- Crowdfunding
- Investor
- Fintech
- Software-as-a-Service
website: https://www.fundable.com
---
