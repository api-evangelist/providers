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
  type: Website
  url: https://www.interintellect.com/
- group: company
  title: ''
  type: About
  url: https://www.interintellect.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.interintellect.com/community
- group: start
  title: ''
  type: SignUp
  url: https://www.interintellect.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.interintellect.com/signin
- group: operate
  title: ''
  type: Support
  url: https://www.interintellect.com/faq
- group: company
  title: ''
  type: Blog
  url: https://blog.interintellect.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interintellect.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interintellect.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/interintellect/security/interintellect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interintellect-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/interintellect/terms/interintellect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/interintellect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/interintellect/privacy/interintellect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/interintellect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/interintellect/eligibility/interintellect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/interintellect-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/interintellect/data-license/interintellect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/interintellect-data-license.yml
created: '2026-07-17'
description: Interintellect is the world's leading salon platform, a creator-led cultural center for intellectual conversation founded in March 2019 by art philosopher Anna Gat. The platform lets people attend and host high-quality salons and discussions online and offline, across philosophy, technology, poetry, history, and the arts, building community around shared intellectual interests. It supports independent thinkers and hosts through ticket revenue, training, and a peer community, with paid membership tiers granting event access, members-only sessions, community forums, and global in-person gatherings. Interintellect is a portfolio company of Bloomberg Beta; it publishes no public API or developer platform, so this profile carries identity and website-property signals rather than API artifacts.
image: https://interintellect.nyc3.digitaloceanspaces.com/salon-images/1742939227754-twitter-bg.jpg
layout: provider
modified: '2026-07-19'
name: Interintellect
nav: Providers
network: true
overview: 'Interintellect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Community, Event, Salon, and Membership.


  Interintellect''s developer surface includes pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.9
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
screenshot: https://apis.io/screenshots/interintellect/interintellect-2026-07-25T222705.png
security:
- kind: domain-security
  name: Interintellect Domain Security
  slug: interintellect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interintellect
tags:
- Company
- Community
- Event
- Salon
- Membership
- Intellectual
- Learning
- Culture
website: https://www.interintellect.com/
---
