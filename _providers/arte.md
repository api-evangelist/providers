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
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: APIs offered through the ARTE developer portal; documentation and keys are behind a GitHub sign-in, and no public contract was found.
  name: ARTE Developer Portal APIs
  slug: arte-developer-portal-apis
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/arte/well-known/arte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arte-well-known.yml
- group: other
  href: https://artifacts.apis.io/arte/hosts/arte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arte-hosts.yml
- group: other
  href: https://artifacts.apis.io/arte/vendors/arte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arte-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arte/security/arte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arte.tv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.arte.tv/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArteGEIE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arte.tv/sites/corporate/conditions-generales-dutilisation-cgu/
coverage:
  checked: '2026-11-24'
  detail: developers.arte.tv renders only a "Sign in using GitHub" screen (57 characters of text), api.arte.tv returns 404 at its root and OPA v3 path, and no public OpenAPI, llms.txt or docs page is reachable anonymously.
  evidence:
  - status: 200
    url: https://developers.arte.tv/
  - status: 404
    url: https://api.arte.tv/
  - status: 404
    url: https://api.arte.tv/api/opa/v3/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: ARTE (ARTE G.E.I.E.) is the Franco-German European public service cultural television channel, operating arte.tv, a multilingual streaming platform for live TV, replay, documentaries, films and series in French, German, English, Spanish, Polish, Italian and Romanian. It runs a developer portal at developers.arte.tv whose content is available only after signing in with GitHub.
image: https://static-cdn.arte.tv/guide/img/SHARE_DEFAULT.jpg
layout: provider
modified: '2026-11-24'
name: ARTE
nav: Providers
network: true
overview: ARTE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Television, Streaming, and Video.
random_paper: 28
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arte/arte-2026-12-08T192952.png
security:
- kind: domain-security
  name: ARTE Domain Security
  slug: arte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arte
tags:
- Company
- Media
- Television
- Streaming
- Video
- Broadcasting
- Culture
website: https://arte.tv/
---
