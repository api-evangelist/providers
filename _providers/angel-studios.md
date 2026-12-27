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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/angel-studios/well-known/angel-studios-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angel-studios-clarity-security.txt
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/angel-studios/llms/angel-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angel-studios-llms.txt
- group: auth
  href: https://artifacts.apis.io/angel-studios/well-known/angel-studios-ir-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angel-studios-ir-security.txt
- group: agent
  href: https://artifacts.apis.io/angel-studios/well-known/angel-studios-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angel-studios-well-known.yml
- group: other
  href: https://artifacts.apis.io/angel-studios/hosts/angel-studios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/angel-studios-hosts.yml
- group: other
  href: https://artifacts.apis.io/angel-studios/vendors/angel-studios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/angel-studios-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.angel.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.angel.com/hc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.angel.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.angel.com/guild/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.angel.com/press
- group: start
  title: ''
  type: Login
  url: https://www.angel.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.angel.com/blog
- group: auth
  href: https://artifacts.apis.io/angel-studios/security/angel-studios-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/angel-studios-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angel-studios/security/angel-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angel-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.angel.com/
- group: commercial
  href: https://artifacts.apis.io/angel-studios/terms/angel-studios-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angel-studios-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/angel-studios/privacy/angel-studios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/angel-studios-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/angel-studios/eligibility/angel-studios-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/angel-studios-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/angel-studios/ai-preferences/angel-studios-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/angel-studios-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/angel-studios/data-license/angel-studios-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angel-studios-data-license.yml
created: '2026-09-24'
description: Angel Studios operates a streaming platform that offers uplifting movies and TV shows for families and individuals seeking inspirational content. The service combines a subscription-based model with a community-driven guild where members can support filmmakers, vote on projects, and access exclusive content. Angel Studios emphasizes purpose-driven storytelling, providing a diverse library across genres such as drama, comedy, documentary, and faith-based programming, while also offering theatrical releases and a marketplace for merchandise.
image: https://images.angelstudios.com/image/upload/c_fill,f_auto,h_630,q_auto,w_1200/v1778524911/angel-studios/seo/angel-opengraph.png
layout: provider
modified: '2026-09-24'
name: Angel Studios
nav: Providers
network: true
overview: 'Angel Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Media, Community, and Faith.


  Angel Studios'' developer surface includes support, pricing, engineering blog, and 19 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 15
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
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angel-studios/angel-studios-2026-10-11T094034.png
security:
- kind: domain-security
  name: Angel Studios Domain Security
  slug: angel-studios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Angel Studios Vulnerability Disclosure
  slug: angel-studios-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: angel-studios
tags:
- Company
- Streaming
- Media
- Community
- Faith
website: https://www.angel.com/
---
