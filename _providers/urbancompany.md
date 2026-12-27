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
  url: https://www.urbancompany.com/
- group: company
  title: ''
  type: Blog
  url: https://www.urbancompany.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.urbancompany.com/helpcenter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.urbancompany.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.urbancompany.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://partner.urbancompany.com
- group: auth
  href: https://artifacts.apis.io/urbancompany/security/urbancompany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbancompany-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/urbancompany/well-known/urbancompany-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urbancompany-well-known.yml
- group: agent
  href: https://artifacts.apis.io/urbancompany/llms/urbancompany-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbancompany-llms.txt
- group: company
  title: ''
  type: About
  url: https://www.urbancompany.com/about
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/urbanclap-engineering
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbanclap-engg
- group: company
  title: ''
  type: InvestorRelations
  url: https://investorrelations.urbancompany.com/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.urbancompany.com/infosec-policy-statement-and-objective
- group: commercial
  href: https://artifacts.apis.io/urbancompany/terms/urbancompany-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urbancompany-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urbancompany/privacy/urbancompany-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urbancompany-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urbancompany/eligibility/urbancompany-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urbancompany-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/urbancompany/ai-preferences/urbancompany-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/urbancompany-ai-preferences.yml
created: '2026-07-17'
description: Urban Company (formerly UrbanClap) is an on-demand home services marketplace that connects customers with trained, hand-picked service professionals for beauty and salon services, cleaning, appliance repair, plumbing, electrical work, painting, and pest control. The Accel-backed platform operates across 40+ cities in India as well as the UAE, Saudi Arabia, and Singapore, and is delivered through its website and mobile apps. Urban Company does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urbancompany.png
layout: provider
modified: '2026-08-08'
name: UrbanCompany
nav: Providers
network: true
overview: 'UrbanCompany is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Home Services, Marketplace, and Beauty.


  UrbanCompany''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 14.3
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urbancompany/urbancompany-2026-09-02T165159.png
security:
- kind: domain-security
  name: UrbanCompany Domain Security
  slug: urbancompany-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbancompany
tags:
- Company
- Consumer
- Home Services
- Marketplace
- Beauty
- Cleaning
- Repair
website: https://www.urbancompany.com/
---
