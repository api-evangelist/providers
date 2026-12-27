---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for AI music generation, providing endpoints for capabilities, generation, and account info.
  name: Aimusicis API
  slug: aimusicis-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/aimusicis-com/plans/aimusicis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimusicis-com/conformance/aimusicis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimusicis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aimusicis-com/llms/aimusicis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimusicis-com/well-known/aimusicis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimusicis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimusicis-com/hosts/aimusicis-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimusicis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimusicis-com/vendors/aimusicis-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimusicis-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicis.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicis.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/aimusicis-com/scopes/aimusicis-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimusicis-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/aimusicis-com/authentication/aimusicis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimusicis-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimusicis-com/security/aimusicis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicis.com
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicis.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicis.com/pricing.md
- group: start
  title: ''
  type: GettingStarted
  url: https://aimusicis.com/docs/getting-started/credits-and-plans
created: '2026-12-23'
description: Aimusicis is an AI‑powered music studio that lets users create full songs from a text prompt, then generate lyrics, stems, mastering, MIDI files and even AI‑generated music videos, all within a single interface. The platform offers over a hundred AI music tools, credit‑based usage, and flexible plans for creators and developers.
image: https://aimusicis.com/preview.png
layout: provider
modified: '2026-12-23'
name: Aimusicis
nav: Providers
network: true
overview: 'Aimusicis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Music, Music Generation, Lyrics Generator, Stem Separation, and Audio Mastering.


  Aimusicis'' developer surface includes authentication, documentation, pricing, getting-started guide, and 11 more developer resources.'
plans:
- name: Aimusicis Plans Pricing
  plan_count: 10
  slug: aimusicis-com-plans-pricing
random_paper: 11
scopes:
- name: Aimusicis Scopes
  scope_count: 2
  slug: aimusicis-com-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 17.9
      score: 30.2
      weight: 0.15
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aimusicis Authentication
  slug: aimusicis-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Aimusicis Domain Security
  slug: aimusicis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimusicis-com
tags:
- AI Music
- Music Generation
- Lyrics Generator
- Stem Separation
- Audio Mastering
- Music Video
- Creator Tools
website: https://aimusicis.com
---
