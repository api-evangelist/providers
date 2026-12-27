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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://with.us/blog/
- group: company
  title: ''
  type: Website
  url: https://with.us/
- group: company
  title: ''
  type: About
  url: https://with.us/about-us
- group: operate
  title: ''
  type: Support
  url: https://with.us/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://with.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://with.us/privacy
- group: auth
  title: ''
  type: Disclosures
  url: https://with.us/disclosures
- group: agent
  href: https://artifacts.apis.io/withco/well-known/withco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withco-well-known.yml
- group: other
  href: https://artifacts.apis.io/withco/well-known/withco-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/withco-robots.txt
- group: agent
  href: https://artifacts.apis.io/withco/llms/withco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withco-llms.txt
- group: auth
  href: https://artifacts.apis.io/withco/security/withco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withco-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/withco/terms/withco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/withco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/withco/privacy/withco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/withco/eligibility/withco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/withco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/withco/ai-preferences/withco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/withco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/withco/data-license/withco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/withco-data-license.yml
created: '2026-07-17'
description: Withco, now operating as With at with.us (the original with.co domain 301-redirects there), is rebuilding main street one share at a time. The company helps small business owners buy the commercial buildings they operate in, stacking the owner's investment, seller financing, and community investor capital to meet the deal price, grounding offers in comparable sales, and giving each business a public investor page to tell its story to potential backers. Withco is a consumer/community real-estate platform and publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/withco.png
layout: provider
modified: '2026-10-06'
name: Withco
nav: Providers
network: true
overview: 'Withco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Small Business, Commercial Real Estate, and Investing.


  Withco''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/withco/withco-2026-09-02T170844.png
security:
- kind: domain-security
  name: Withco Domain Security
  slug: withco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: withco
tags:
- Company
- Real Estate
- Small Business
- Commercial Real Estate
- Investing
- Community Ownership
- Main Street
website: https://with.us/
---
