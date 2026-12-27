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
  href: https://artifacts.apis.io/newsmind-app/well-known/newsmind-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newsmind-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/newsmind-app/hosts/newsmind-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newsmind-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/newsmind-app/vendors/newsmind-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newsmind-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/newsmind-app/security/newsmind-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsmind-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newsmind.app/
- group: docs
  title: ''
  type: Documentation
  url: https://newsmind.app/install
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsmind.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newsmind.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://newsmind.app/auth/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://newsmind.app/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.newsmind.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Newsmind provides an RSS-to-MCP service that lets AI assistants like ChatGPT, Claude, and Gemini query and summarize news feeds. Users can add RSS feeds, get semantic search, and receive AI-generated briefings. The platform offers free trials, tiered pricing, and integrates via OAuth with major AI platforms. It emphasizes open standards (MCP, OpenAPI) and privacy, with a focus on delivering up-to-date, full-article content across multiple feeds.
image: https://newsmind.app/og-image.png
layout: provider
modified: '2026-11-19'
name: Newsmind
nav: Providers
network: true
overview: 'Newsmind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, RSS, News, and MCP.


  Newsmind''s developer surface includes documentation, signup flow, pricing, and 7 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
  name: Newsmind Domain Security
  slug: newsmind-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newsmind-app
tags:
- Company
- Artificial Intelligence
- RSS
- News
- MCP
- Software-as-a-Service
website: https://newsmind.app/
---
