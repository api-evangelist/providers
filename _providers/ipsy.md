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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ipsy.com
- group: company
  title: ''
  type: Blog
  url: https://www.ipsy.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ipsy.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.ipsy.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ipsy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ipsy.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.ipsy.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/ipsy/security/ipsy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ipsy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ipsy/security/ipsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipsy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ipsy/terms/ipsy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ipsy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ipsy/privacy/ipsy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ipsy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ipsy/eligibility/ipsy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ipsy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ipsy/ai-preferences/ipsy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ipsy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ipsy/data-license/ipsy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ipsy-data-license.yml
created: '2026-07-17'
description: IPSY is a personalized beauty subscription company founded in 2011 by Michelle Phan, Marcelo Camberos, and Jennifer Goldfarb. Members take a detailed beauty quiz and receive monthly curated "Glam Bag" drops of deluxe samples and full-size makeup, skincare, hair, and fragrance products across tiers (Original, Boxycharm, and Ultimate). IPSY operates as a direct-to-consumer commerce and membership platform under the BFA Industries umbrella; it exposes no public developer API, running on internal GraphQL and REST services with Auth0-based consumer identity. This API Evangelist profile tracks IPSY's public web, security, and identity surface rather than a documented developer program.
image: https://cdn-cf.ipsy.com/contentAsset/image/3dec557d-7a11-45be-ae7a-1dd0b41b3918/fileAsset?byInode=1
layout: provider
modified: '2026-07-19'
name: Ipsy
nav: Providers
network: true
overview: 'Ipsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, Subscription, and E-Commerce.


  Ipsy''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipsy/ipsy-2026-07-25T222847.png
security:
- kind: domain-security
  name: Ipsy Domain Security
  slug: ipsy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ipsy Vulnerability Disclosure
  slug: ipsy-vulnerability-disclosure
  summary_line: contact published
slug: ipsy
tags:
- Company
- Beauty
- Cosmetics
- Subscription
- E-Commerce
- Direct to Consumer
- Personalization
- Membership
website: https://www.ipsy.com
---
