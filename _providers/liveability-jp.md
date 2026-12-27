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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/liveability-jp/well-known/liveability-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liveability-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/liveability-jp/hosts/liveability-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveability-jp-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveability.jp/terms
- group: start
  title: ''
  type: SignUp
  url: https://liveability.jp/my/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveability.jp/privacy
- group: auth
  href: https://artifacts.apis.io/liveability-jp/security/liveability-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveability-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liveability.jp/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI or other machine‑readable contract found on liveability.jp (404 on /openapi.json)
  evidence:
  - status: 404
    url: https://liveability.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Liveability provides an AI‑first MCP service that scores the livability of any Japanese address. By submitting an address, users receive a 0‑100 overall score and breakdown across six categories such as shopping, medical, transit, education, nature, and safety. The service is available via a public REST API (POST /evaluate) and an MCP server for LLM integration, with free API keys obtainable on the site. It targets residents, real‑estate agents, and developers seeking data‑driven location insights across Japan, especially the Kansai region.
image: https://liveability.jp/og.png
layout: provider
modified: '2026-11-17'
name: Liveability
nav: Providers
network: true
overview: 'Liveability is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Livability, and Japan.


  Liveability''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveability-jp/liveability-jp-2026-12-08T224951.png
security:
- kind: domain-security
  name: Liveability Domain Security
  slug: liveability-jp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: liveability-jp
tags:
- Company
- Artificial Intelligence
- MCP
- Livability
- Japan
- Real Estate
website: https://liveability.jp/
---
