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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://coffeemeetsbagel.com/
- group: company
  title: ''
  type: Blog
  url: https://coffeemeetsbagel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://coffeemeetsbagel.zendesk.com/hc/en-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coffeemeetsbagel.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coffeemeetsbagel.com/privacy
- group: auth
  href: https://artifacts.apis.io/coffee-meets-bagel/security/coffee-meets-bagel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coffee-meets-bagel-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coffee-meets-bagel/terms/coffee-meets-bagel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coffee-meets-bagel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coffee-meets-bagel/privacy/coffee-meets-bagel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coffee-meets-bagel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coffee-meets-bagel/eligibility/coffee-meets-bagel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coffee-meets-bagel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coffee-meets-bagel/ai-preferences/coffee-meets-bagel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coffee-meets-bagel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coffee-meets-bagel/data-license/coffee-meets-bagel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coffee-meets-bagel-data-license.yml
created: '2026-07-17'
description: Coffee Meets Bagel (CMB) is a consumer dating application built for people seeking serious, committed relationships rather than casual swiping. Founded by three sisters, the app uses a curated daily-match model and reports over 150 million matches, with the large majority of its daters looking for a long-term partner. The company operates a mobile-first product for iOS and Android across the US, Canada, and worldwide markets, supported by a premium subscription tier. It was surfaced in the API Evangelist network as a portfolio company of DCM Ventures. Coffee Meets Bagel publishes no public developer or partner API, no OpenAPI/AsyncAPI specifications, and no /.well-known discovery surface; this profile therefore carries company identity, verified public web properties, and a domain-security probe only.
image: https://framerusercontent.com/assets/CPaXwmWNrhyKoEf3zu2k8Bukls.jpg
layout: provider
modified: '2026-07-18'
name: Coffee Meets Bagel
nav: Providers
network: true
overview: 'Coffee Meets Bagel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Dating, Dating App, and Social.


  Coffee Meets Bagel''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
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
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/coffee-meets-bagel/coffee-meets-bagel-2026-07-25T205956.png
security:
- kind: domain-security
  name: Coffee Meets Bagel Domain Security
  slug: coffee-meets-bagel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coffee-meets-bagel
tags:
- Company
- Consumer
- Dating
- Dating App
- Social
- Relationships
- Mobile App
website: https://coffeemeetsbagel.com/
---
