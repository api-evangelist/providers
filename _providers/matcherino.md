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
- group: auth
  href: https://artifacts.apis.io/matcherino/security/matcherino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matcherino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matcherino.com/
- group: start
  title: ''
  type: Login
  url: https://matcherino.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matcherino.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matcherino.com/Privacy%20Policy/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/matcherino/en/collections/208783-matcherino-platform-faq
- group: commercial
  href: https://artifacts.apis.io/matcherino/terms/matcherino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matcherino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matcherino/privacy/matcherino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matcherino-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matcherino/eligibility/matcherino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matcherino-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/matcherino/ai-preferences/matcherino-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/matcherino-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/matcherino/data-license/matcherino-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matcherino-data-license.yml
created: '2026-07-17'
description: Matcherino is an esports crowdfunding and tournament-management platform that provides monetization infrastructure for competitive gaming events of every scale, from college clubs to stadium finals. Its stack covers prize-pool crowdfunding, brackets, player signups, ticketing and entry fees, streaming overlays, sponsor activation, and a publisher dashboard for distributing cash and in-game prizes. Matcherino handles global payouts to organizers and winners across 120+ countries with tax-form collection, and surfaces real-time analytics for organizers, sponsors, and publishers. The company reports having paid out more than $5.2M across 14,000+ tournaments. Matcherino is a Techstars-backed company; it does not currently publish a public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matcherino.png
layout: provider
modified: '2026-07-20'
name: Matcherino
nav: Providers
network: true
overview: 'Matcherino is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Gaming, Tournaments, and Crowdfunding.


  Matcherino''s developer surface includes support and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matcherino/matcherino-2026-07-25T230357.png
security:
- kind: domain-security
  name: Matcherino Domain Security
  slug: matcherino-domain-security
  summary_line: TLSv1.3 · DMARC
slug: matcherino
tags:
- Company
- Esports
- Gaming
- Tournaments
- Crowdfunding
- Payments
- Payouts
- Sponsorship
website: https://matcherino.com/
---
