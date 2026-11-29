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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/upfit-mobile/llms/upfit-mobile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upfit-mobile-llms.txt
- group: other
  href: https://artifacts.apis.io/upfit-mobile/hosts/upfit-mobile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upfit-mobile-hosts.yml
- group: other
  href: https://artifacts.apis.io/upfit-mobile/vendors/upfit-mobile-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upfit-mobile-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upfit.mobile/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.upfit.mobile/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upfit.mobile/privacy-policy
- group: auth
  href: https://artifacts.apis.io/upfit-mobile/security/upfit-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upfit-mobile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upfit.mobile/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or documentation pages.
  evidence:
  - status: 404
    url: https://api.upfit.mobile/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UpFit, Inc. offers an iPhone app that uses the front‑camera to count repetitions and provide spoken form‑correction cues during bodyweight home workouts. The app processes video locally, never uploading recordings, and includes AI‑driven coaching, free basic access with a three‑day trial, and optional premium plans. UpFit aims to improve workout safety and effectiveness for users training at home without equipment.
image: https://www.upfit.mobile/mockups/duo-iphone-17-pro-silver-mockup.png
layout: provider
modified: '2026-11-27'
name: UpFit, Inc.
nav: Providers
network: true
overview: 'UpFit, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Mobile App, Health, and iOS.


  UpFit, Inc.''s developer surface includes support and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 12.1
      score: 5.9
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UpFit, Inc. Domain Security
  slug: upfit-mobile-domain-security
  summary_line: TLSv1.3 · HSTS
slug: upfit-mobile
tags:
- Fitness
- Artificial Intelligence
- Mobile App
- Health
- iOS
website: https://www.upfit.mobile/
---
