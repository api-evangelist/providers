---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public catalog and quotes; private order access and approved prepaid spending.
  name: TvojeLajky Agent API
  slug: tvojelajky-agent-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/tvojelajky-cz/conformance/tvojelajky-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tvojelajky-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tvojelajky-cz/llms/tvojelajky-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tvojelajky-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/tvojelajky-cz/well-known/tvojelajky-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tvojelajky-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/tvojelajky-cz/hosts/tvojelajky-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tvojelajky-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/tvojelajky-cz/vendors/tvojelajky-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tvojelajky-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tvojelajky-cz/scopes/tvojelajky-cz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tvojelajky-cz-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tvojelajky-cz/authentication/tvojelajky-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tvojelajky-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tvojelajky-cz/security/tvojelajky-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvojelajky-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tvojelajky.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://tvojelajky.cz/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tvojelajky.cz/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tvojelajky.cz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tvojelajky.cz/privacy
created: '2026-11-27'
description: TvojeLajky.cz offers paid services to boost Instagram and TikTok presence, providing followers, likes, and video views. Established in 2015, it operates from Jindřichův Hradec, Czech Republic, and serves customers seeking rapid social media growth through its web platform.
image: https://tvojelajky.cz/logo.webp
layout: provider
modified: '2026-11-27'
name: TvojeLajky.cz
nav: Providers
network: true
overview: 'TvojeLajky.cz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Instagram, TikTok, and Followers.


  TvojeLajky.cz''s developer surface includes authentication, documentation, API reference, and 10 more developer resources.'
random_paper: 37
scopes:
- name: TvojeLajky.cz Scopes
  scope_count: 4
  slug: tvojelajky-cz-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 15.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TvojeLajky.cz Authentication
  slug: tvojelajky-cz-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: TvojeLajky.cz Domain Security
  slug: tvojelajky-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tvojelajky-cz
tags:
- Instagram
- TikTok
- Followers
website: https://tvojelajky.cz/
---
