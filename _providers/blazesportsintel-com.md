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
api_count: 1
apis:
- description: Provides college baseball scores, standings, polls, team and player data via a REST API as described on the pricing page.
  name: Blaze Sports Intel API
  slug: blaze-sports-intel-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/blazesportsintel-com/security/blazesportsintel-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blazesportsintel-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/blazesportsintel-com/llms/blazesportsintel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blazesportsintel-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/blazesportsintel-com/well-known/blazesportsintel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blazesportsintel-com-security.txt
- group: agent
  href: https://artifacts.apis.io/blazesportsintel-com/well-known/blazesportsintel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blazesportsintel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/blazesportsintel-com/hosts/blazesportsintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blazesportsintel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blazesportsintel-com/vendors/blazesportsintel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blazesportsintel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blazesportsintel.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://blazesportsintel.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blazesportsintel.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://blazesportsintel.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://blazesportsintel.com/college-baseball/news/
- group: start
  title: ''
  type: Login
  url: https://blazesportsintel.com/auth/login/
- group: auth
  href: https://artifacts.apis.io/blazesportsintel-com/security/blazesportsintel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blazesportsintel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blazesportsintel-com/security/blazesportsintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blazesportsintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blazesportsintel.com/
- group: commercial
  href: https://artifacts.apis.io/blazesportsintel-com/terms/blazesportsintel-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blazesportsintel-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blazesportsintel-com/privacy/blazesportsintel-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blazesportsintel-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blazesportsintel-com/eligibility/blazesportsintel-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blazesportsintel-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blazesportsintel-com/ai-preferences/blazesportsintel-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blazesportsintel-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blazesportsintel-com/data-license/blazesportsintel-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blazesportsintel-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Pricing page provides API description but no OpenAPI or other machine-readable contract is available.
  evidence:
  - status: 200
    url: https://blazesportsintel.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Blaze Sports Intel is a sports intelligence company that turns difficult ideas into usable perspective through the language of sport. Performance is the outcome, perspective is the mechanism, sport is the interface, and college baseball is the flagship proof. It provides detailed college baseball scores, standings, polls, team and player pages, and original editorial, all with source attribution and fetched timestamps.
image: https://blazesportsintel.com/brand/og/og-homepage-emblem.png
layout: provider
modified: '2026-11-02'
name: Blaze Sports Intel
nav: Providers
network: true
overview: 'Blaze Sports Intel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Baseball, Analytics, Data, and Intelligence.


  Blaze Sports Intel''s developer surface includes support, pricing, and 18 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blaze Sports Intel Domain Security
  slug: blazesportsintel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blaze Sports Intel Vulnerability Disclosure
  slug: blazesportsintel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blazesportsintel-com
tags:
- Sports
- Baseball
- Analytics
- Data
- Intelligence
website: https://blazesportsintel.com/
---
