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
  href: https://artifacts.apis.io/goodfirms/security/goodfirms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodfirms-domain-security.yml
- group: company
  title: GoodFirms Website
  type: Website
  url: https://www.goodfirms.co/
- group: company
  title: GoodFirms Blog
  type: Blog
  url: https://www.goodfirms.co/blog
- group: other
  title: Service Categories
  type: Directory
  url: https://www.goodfirms.co/directories
- group: other
  title: GoodBox Widgets
  type: Widget
  url: https://www.goodfirms.co/featured-goodbox
- group: other
  title: Featured Badge
  type: Badge
  url: https://www.goodfirms.co/featured-badge
- group: commercial
  title: Boost Your Profile
  type: Pricing
  url: https://www.goodfirms.co/boost-your-profile
- group: operate
  title: Help Center
  type: Support
  url: https://help.goodfirms.co/
- group: operate
  title: Contact GoodFirms
  type: Contact
  url: https://www.goodfirms.co/contact-us
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.goodfirms.co/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.goodfirms.co/privacy
- group: company
  title: GoodFirms on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/goodfirms
- group: commercial
  href: https://artifacts.apis.io/goodfirms/terms/goodfirms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodfirms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodfirms/privacy/goodfirms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodfirms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodfirms/eligibility/goodfirms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodfirms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodfirms/ai-preferences/goodfirms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodfirms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodfirms/data-license/goodfirms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodfirms-data-license.yml
created: '2026-03-24'
description: GoodFirms is a B2B research, ratings, and reviews platform that helps service seekers find the best IT services providers, software, and freelancers across various business categories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goodfirms.png
layout: provider
modified: '2026-04-28'
name: GoodFirms
nav: Providers
network: true
overview: 'GoodFirms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, IT Services, and Software Reviews.


  GoodFirms'' developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/goodfirms/goodfirms-2026-06-20T182026.png
security:
- kind: domain-security
  name: GoodFirms Domain Security
  slug: goodfirms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goodfirms
tags:
- B2B
- IT Services
- Software Reviews
website: https://www.goodfirms.co/
---
