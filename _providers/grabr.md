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
  url: https://grabr.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://grabr.io/en/how-grabr-works
- group: operate
  title: ''
  type: Support
  url: https://help.grabr.io/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grabr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grabr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grabr.io/privacy
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/grabr-global-shopping/id992182861
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=io.grabr
- group: auth
  href: https://artifacts.apis.io/grabr/security/grabr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grabr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/grabr/terms/grabr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grabr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grabr/privacy/grabr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grabr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grabr/eligibility/grabr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grabr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grabr/ai-preferences/grabr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grabr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grabr/data-license/grabr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grabr-data-license.yml
created: '2026-07-17'
description: Grabr is a peer-to-peer cross-border shopping marketplace, founded in 2015 in San Francisco, that connects shoppers wanting products unavailable or expensive in their home country with travelers who deliver those items during trips in exchange for a reward. Grabr handles secure online payments, calculates duties and fees upfront, and holds funds in escrow until delivery is confirmed, operating across 75+ countries. It is a consumer mobile-app marketplace (iOS and Android) with a sibling fintech product, GrabrFi (US banking for non-residents). Grabr does not publish a public developer API, OpenAPI, or developer portal; this profile captures its identity, support, legal, and domain-security surface for the API Evangelist network.
image: https://github.com/grabr.png
layout: provider
modified: '2026-07-19'
name: Grabr
nav: Providers
network: true
overview: 'Grabr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Cross-Border Commerce, Peer-to-Peer, and Shopping.


  Grabr''s developer surface includes getting-started guide, support, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.3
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
security:
- kind: domain-security
  name: Grabr Domain Security
  slug: grabr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: grabr
tags:
- Company
- Marketplace
- Cross-Border Commerce
- Peer-to-Peer
- Shopping
- Delivery
- Travel
- Fintech
- Consumer
website: https://grabr.io/
---
