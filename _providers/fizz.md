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
- group: auth
  href: https://artifacts.apis.io/fizz/security/fizz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fizz-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://fizzsocial.notion.site/Fizz-Vulnerability-Disclosure-Policy-b32371f595344efb8cacfea9160bed73
- group: auth
  href: https://artifacts.apis.io/fizz/security/fizz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fizz-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fizz/well-known/fizz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fizz-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fizz/well-known/fizz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fizz-security.txt
- group: company
  title: ''
  type: Website
  url: https://fizz.social
- group: company
  title: ''
  type: Blog
  url: https://fizz.social/blog
- group: operate
  title: ''
  type: Support
  url: https://fizz.social/FAQ
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fizz.social/Guidelines-and-Policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fizz.social/Guidelines-and-Policies/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://fizz.social/Press
- group: commercial
  href: https://artifacts.apis.io/fizz/terms/fizz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fizz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fizz/privacy/fizz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fizz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fizz/eligibility/fizz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fizz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fizz/ai-preferences/fizz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fizz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fizz/data-license/fizz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fizz-data-license.yml
created: '2026-07-17'
description: Fizz is a social platform built for college campuses, connecting students within their own school communities across 700+ campuses in the United States. Founded by Stanford students, Fizz gives verified students an anonymous, hyper-local feed to find their community and join the conversation, buy and sell through Fizz Marketplace, and engage under community values of being supportive, curious, honest, and brave. The platform is backed by Lightspeed Venture Partners and NEA. Fizz is a consumer mobile social app and does not publish a public developer API, SDKs, or API documentation; this API Evangelist profile captures its public web, legal, and security surface for network discovery and monitoring.
image: https://fizz.social/favicon.ico
layout: provider
modified: '2026-07-19'
name: Fizz
nav: Providers
network: true
overview: 'Fizz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Social Network, Community, and Campus.


  Fizz''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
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
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fizz/fizz-2026-07-25T214655.png
security:
- kind: domain-security
  name: Fizz Domain Security
  slug: fizz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fizz Vulnerability Disclosure
  slug: fizz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fizz
tags:
- Company
- Social
- Social Network
- Community
- Campus
- Higher Education
- Students
- Consumer
- Mobile
- Marketplace
- Gen Z
- College
- Advertising
website: https://fizz.social
---
