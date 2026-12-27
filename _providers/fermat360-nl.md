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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fermat360-nl/llms/fermat360-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fermat360-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/fermat360-nl/well-known/fermat360-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fermat360-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/fermat360-nl/hosts/fermat360-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fermat360-nl-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fermat360.nl/privacy
- group: start
  title: ''
  type: Login
  url: https://fermat360.nl/login
- group: auth
  href: https://artifacts.apis.io/fermat360-nl/security/fermat360-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fermat360-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fermat360.nl/
- group: start
  title: ''
  type: GettingStarted
  url: https://fermat360.nl/demo
- group: operate
  title: ''
  type: Support
  url: https://fermat360.nl/beveiliging
- group: company
  title: ''
  type: Blog
  url: https://fermat360.nl/artikelen
coverage:
  checked: '2026-11-07'
  detail: No machine‑readable API contract (OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL) was found on the provider's website or API hosts.
  evidence:
  - status: 200
    url: https://fermat360.nl/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Fermat 360 is a Dutch software platform that enables law firms, corporate lawyers and independent jurists to search Dutch case law and legislation using AI chat and document generation, with source citations for each answer. It provides a secure, office‑level environment, integrating AI assistants like Claude and ChatGPT, and offers a subscription model per user per month.
image: https://fermat360.nl/og.png
layout: provider
modified: '2026-11-07'
name: Fermat 360
nav: Providers
network: true
overview: 'Fermat 360 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Search, Netherlands, and Software-as-a-Service.


  Fermat 360''s developer surface includes getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fermat 360 Domain Security
  slug: fermat360-nl-domain-security
  summary_line: DMARC
slug: fermat360-nl
tags:
- Legal Tech
- Artificial Intelligence
- Search
- Netherlands
- Software-as-a-Service
website: https://fermat360.nl/
---
