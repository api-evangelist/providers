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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.backbone.com/policies/en/
- group: agent
  href: https://artifacts.apis.io/playbackbone-com/llms/playbackbone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playbackbone-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/playbackbone-com/well-known/playbackbone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playbackbone-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/playbackbone-com/hosts/playbackbone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/playbackbone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/playbackbone-com/vendors/playbackbone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/playbackbone-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backbone.com/pages/terms/
- group: auth
  title: ''
  type: Security
  url: https://backbone.com/pages/security
- group: company
  title: ''
  type: Newsroom
  url: https://backbone.com/pages/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.backbone.com/hc/en-us/sections/30457641475991-Getting-Started-with-Backbone-Pro
- group: docs
  title: ''
  type: Documentation
  url: https://help.backbone.com/
- group: auth
  href: https://artifacts.apis.io/playbackbone-com/security/playbackbone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playbackbone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playbackbone.com/
- group: commercial
  href: https://artifacts.apis.io/playbackbone-com/terms/playbackbone-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playbackbone-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playbackbone-com/privacy/playbackbone-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playbackbone-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/playbackbone-com/eligibility/playbackbone-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playbackbone-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/playbackbone-com/ai-preferences/playbackbone-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/playbackbone-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/playbackbone-com/data-license/playbackbone-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/playbackbone-com-data-license.yml
created: '2026-10-22'
description: Backbone sells handheld gaming controllers and devices, such as the Backbone Pro and Backbone One, along with the Backbone App that lets gamers play mobile, console, and PC games on their phones or stream from cloud services. The products target gamers who want portable, low‑latency control for services like Xbox Cloud Gaming, PlayStation Remote Play, Steam Link, Apple Arcade, and NVIDIA GeForce NOW.
image: http:///backbone.com/cdn/shop/files/og-preview_e29fc957-c09b-47d4-8a14-9f39c2f06e07.jpg?v=1628717523
layout: provider
modified: '2026-10-22'
name: Backbone
nav: Providers
network: true
overview: 'Backbone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming Controllers, Mobile Gaming, Cloud Gaming, Console Accessories, and Gaming App.


  Backbone''s developer surface includes getting-started guide, documentation, and 15 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playbackbone-com/playbackbone-com-2026-11-03T141316.png
security:
- kind: domain-security
  name: Backbone Domain Security
  slug: playbackbone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playbackbone-com
tags:
- Gaming Controllers
- Mobile Gaming
- Cloud Gaming
- Console Accessories
- Gaming App
website: https://playbackbone.com/
---
