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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Lugara travel tracking platform, as documented in the developer docs.
  name: Lugara API
  slug: lugara-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lugara-me/llms/lugara-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lugara-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/lugara-me/well-known/lugara-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lugara-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/lugara-me/hosts/lugara-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lugara-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/lugara-me/vendors/lugara-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lugara-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lugara.me/terms
- group: start
  title: ''
  type: SignUp
  url: https://lugara.me/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lugara.me/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://lugara.me/docs
- group: auth
  href: https://artifacts.apis.io/lugara-me/security/lugara-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lugara-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lugara.me/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lugara.me/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: Documentation is served as HTML with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://lugara.me/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Lugara provides a privacy‑first travel tracking platform for modern explorers, nomads, and frequent travelers. Users can create a profile that automatically logs trips, visualizes journeys on an interactive globe, and generates detailed statistics such as visited countries, continents, and travel timelines. The service emphasizes data ownership, allowing users to share their travel profiles publicly or keep them private, and integrates with social platforms for seamless updates. Built with fast sign‑up and AI‑assisted trip entry, Lugara aims to turn travel experiences into meaningful insights while respecting user privacy and offering features like tax‑residency tracking for digital nomads.
image: https://lugara.me/_astro/og-image.GxRQxXrT.png
layout: provider
modified: '2026-11-17'
name: Lugara
nav: Providers
network: true
overview: 'Lugara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Privacy, Data Insights, Nomads, and Explorer.


  Lugara''s developer surface includes signup flow, documentation, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lugara-me/lugara-me-2026-12-08T225516.png
security:
- kind: domain-security
  name: Lugara Domain Security
  slug: lugara-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lugara-me
tags:
- Travel
- Privacy
- Data Insights
- Nomads
- Explorer
website: https://lugara.me/
---
