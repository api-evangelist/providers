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
  type: Blog
  url: https://community.themomproject.com/the-study
- group: company
  title: ''
  type: BlogRSS
  url: https://community.themomproject.com/the-study/rss.xml
- group: company
  title: ''
  type: Website
  url: https://themomproject.com/
- group: company
  title: ''
  type: About
  url: https://work.themomproject.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.themomproject.com/
- group: start
  title: ''
  type: SignUp
  url: https://themomproject.com/mom/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://work.themomproject.com/access
- group: commercial
  title: ''
  type: TermsOfService
  url: https://themomproject.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://themomproject.com/privacy_policy
- group: auth
  href: https://artifacts.apis.io/the-mom-project/security/the-mom-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-mom-project-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/the-mom-project/terms/the-mom-project-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-mom-project-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-mom-project/privacy/the-mom-project-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-mom-project-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-mom-project/eligibility/the-mom-project-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-mom-project-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-mom-project/ai-preferences/the-mom-project-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-mom-project-ai-preferences.yml
created: '2026-07-17'
description: The Mom Project is a talent marketplace that connects skilled professionals (with a focus on mothers and caregivers) to remote, hybrid, and onsite roles at family-friendly employers. The platform pairs a community of hundreds of thousands of vetted candidates with thousands of companies through job matching, curated talent search, and managed hiring services such as pay-per-hire and access plans. It was surfaced as a portfolio company of Initialized Capital and profiled in the API Evangelist network. As of this enrichment pass, The Mom Project operates a consumer/employer web product and consumes third-party APIs (for example a Docusign eSignature integration for hiring workflows) but does not publish a public developer portal, API reference, OpenAPI, or other machine-readable API surface of its own.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-mom-project.png
layout: provider
modified: '2026-10-06'
name: The Mom Project
nav: Providers
network: true
overview: 'The Mom Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Talent, Hiring, and Recruiting.


  The Mom Project''s developer surface includes engineering blog, support, signup flow, pricing, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/the-mom-project/the-mom-project-2026-09-02T163359.png
security:
- kind: domain-security
  name: The Mom Project Domain Security
  slug: the-mom-project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-mom-project
tags:
- Company
- Marketplace
- Talent
- Hiring
- Recruiting
- Job
- Future Of Work
website: https://themomproject.com/
---
