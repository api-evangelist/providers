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
  url: https://channelmeter.com/blog/
- group: company
  title: ''
  type: Website
  url: https://channelmeter.com
- group: start
  title: ''
  type: SignUp
  url: https://channelmeter.com/signup
- group: start
  title: ''
  type: Login
  url: https://channelmeter.com/signin
- group: operate
  title: ''
  type: Support
  url: https://channelmeter.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://channelmeter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://channelmeter.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/channelmeter
- group: auth
  href: https://artifacts.apis.io/channelmeter/security/channelmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channelmeter-domain-security.yml
- group: other
  href: https://artifacts.apis.io/channelmeter/well-known/channelmeter-content-signal.yml
  title: ''
  type: ContentSignal
  url: well-known/channelmeter-content-signal.yml
- group: agent
  href: https://artifacts.apis.io/channelmeter/llms/channelmeter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/channelmeter-llms.txt
- group: commercial
  href: https://artifacts.apis.io/channelmeter/terms/channelmeter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/channelmeter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/channelmeter/privacy/channelmeter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/channelmeter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/channelmeter/eligibility/channelmeter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/channelmeter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/channelmeter/ai-preferences/channelmeter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/channelmeter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/channelmeter/data-license/channelmeter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/channelmeter-data-license.yml
created: '2026-07-17'
description: ChannelMeter is a creator management and payments platform for multi-channel networks, agencies, and brands. Founded in 2012 and headquartered in San Francisco, it provides an all-in-one suite for creator discovery, onboarding, contract management, analytics, and automated global payouts. Its Creator Pay product moves money to creators across 21+ currencies and 50+ countries, and Creator Cash offers cash advances to creators. ChannelMeter reports having processed over $1B in payments to more than one million creators, working with Stripe and Fifth Third Bank for financial services. The company is backed by 500 Global.
image: https://channelmeter.com/img/logo-color-25ccee0e11d204599c7ae19d4572abff.svg
layout: provider
modified: '2026-10-06'
name: ChannelMeter
nav: Providers
network: true
overview: 'ChannelMeter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Creator Management, Payments, and Payouts.


  ChannelMeter''s developer surface includes engineering blog, signup flow, support, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/channelmeter/channelmeter-2026-07-25T205048.png
security:
- kind: domain-security
  name: ChannelMeter Domain Security
  slug: channelmeter-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: channelmeter
tags:
- Company
- Creator Economy
- Creator Management
- Payments
- Payouts
- Analytics
- Influencer Marketing
- Fintech
website: https://channelmeter.com
---
