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
- description: API for Untitled movie platform
  name: Untitled Movie API
  slug: untitled-movie-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/untitled-movie/well-known/untitled-movie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/untitled-movie-well-known.yml
- group: other
  href: https://artifacts.apis.io/untitled-movie/hosts/untitled-movie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/untitled-movie-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://untitled.movie/terms
- group: operate
  title: ''
  type: Support
  url: https://untitled.movie/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://untitled.movie/privacy
- group: auth
  href: https://artifacts.apis.io/untitled-movie/security/untitled-movie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/untitled-movie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://untitled.movie/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://untitled.movie/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Untitled is an AI‑powered platform that helps filmmakers develop their movies from the first spark of an idea through storyboarding, script drafting, and collaborative production planning. Users can co‑author with an intelligent assistant, organize scenes, manage crew tasks, and generate visual storyboards, all within a web‑based workspace designed for creative teams. The service aims to streamline the pre‑production workflow, reduce friction between writers, directors, and producers, and accelerate the path from concept to a polished pitch deck.
image: https://untitled.movie/assets/social/og-en-a87e1ead.jpg
layout: provider
modified: '2026-11-27'
name: Untitled
nav: Providers
network: true
overview: 'Untitled is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Filmmaking, Collaboration, and Pre-Production.


  Untitled''s developer surface includes support and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Untitled Domain Security
  slug: untitled-movie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: untitled-movie
tags:
- Company
- Artificial Intelligence
- Filmmaking
- Collaboration
- Pre-Production
website: https://untitled.movie/
---
