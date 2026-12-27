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
  type: BlogRSS
  url: https://opensponsorship.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://opensponsorship.com
- group: commercial
  title: ''
  type: Pricing
  url: https://opensponsorship.com/pricing/brand
- group: start
  title: ''
  type: SignUp
  url: https://opensponsorship.com/registration
- group: start
  title: ''
  type: Login
  url: https://opensponsorship.com/login
- group: company
  title: ''
  type: Blog
  url: https://opensponsorship.com/blog
- group: operate
  title: ''
  type: Support
  url: https://opensponsorship.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensponsorship.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensponsorship.com/privacy
- group: auth
  href: https://artifacts.apis.io/opensponsorship/security/opensponsorship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensponsorship-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/opensponsorship/terms/opensponsorship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opensponsorship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opensponsorship/privacy/opensponsorship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opensponsorship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opensponsorship/eligibility/opensponsorship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opensponsorship-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opensponsorship/ai-preferences/opensponsorship-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opensponsorship-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opensponsorship/data-license/opensponsorship-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opensponsorship-data-license.yml
created: '2026-07-17'
description: OpenSponsorship is a two-sided sports sponsorship and influencer marketing marketplace that connects brands with a network of more than 25,000 professional athletes, teams, sports creators, and health and wellness influencers across 150+ sports. Brands pay a monthly subscription to search the roster, post campaigns, submit proposals, manage contracts, and track ROI, while athletes and their agents join for free with OpenSponsorship taking a commission on secured deals. The platform layers AI-based matching, social-content search, campaign management, and reporting on top of a managed service that handles matching, outreach, contracts, and reporting. OpenSponsorship exposes no public developer API at this time; this profile captures its public identity and web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opensponsorship.png
layout: provider
modified: '2026-10-06'
name: OpenSponsorship
nav: Providers
network: true
overview: 'OpenSponsorship is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sponsorship, Sports, Influencer Marketing, and Marketplace.


  OpenSponsorship''s developer surface includes pricing, signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.8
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
screenshot: https://apis.io/screenshots/opensponsorship/opensponsorship-2026-08-07T190643.png
security:
- kind: domain-security
  name: OpenSponsorship Domain Security
  slug: opensponsorship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opensponsorship
tags:
- Company
- Sponsorship
- Sports
- Influencer Marketing
- Marketplace
- Athletes
- Advertising
website: https://opensponsorship.com
---
