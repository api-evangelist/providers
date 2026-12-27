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
  url: https://www.cameo.com
- group: operate
  title: ''
  type: Support
  url: https://help.cameo.com
- group: company
  title: ''
  type: Blog
  url: https://www.cameo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cameo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cameo.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.cameo.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.cameo.com/login
- group: auth
  href: https://artifacts.apis.io/cameo/security/cameo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cameo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cameo/llms/cameo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cameo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cameo/terms/cameo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cameo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cameo/privacy/cameo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cameo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cameo/eligibility/cameo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cameo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cameo/data-license/cameo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cameo-data-license.yml
created: '2026-07-17'
description: Cameo is a consumer marketplace for personalized video messages from celebrities, athletes, musicians, comedians, and creators. Fans book a custom shout-out by sending a short script with personal details, and the talent records and delivers a bespoke video, typically within seven days, for occasions like birthdays, milestones, and celebrations. Cameo also runs Cameo for Business for branded talent content, sells gift cards, and offers a Red Carpet Rewards loyalty program. Cameo does not publish a public developer API or OpenAPI; this profile tracks the company's public web, help, and security surface.
image: https://www.cameo.com/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: Cameo
nav: Providers
network: true
overview: 'Cameo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Video, Marketplace, and Celebrity.


  Cameo''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cameo/cameo-2026-07-25T204302.png
security:
- kind: domain-security
  name: Cameo Domain Security
  slug: cameo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cameo
tags:
- Company
- Consumer
- Video
- Marketplace
- Celebrity
- Entertainment
- Personalized Video
- Creator Economy
website: https://www.cameo.com
---
