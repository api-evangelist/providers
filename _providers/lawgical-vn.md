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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lawgical provides AI‑enhanced access to Vietnamese legal texts via a searchable API. Documentation is available at the provided URL.
  name: Lawgical API
  slug: lawgical-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lawgical-vn/plans/lawgical-vn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawgical-vn-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lawgical-vn/authentication/lawgical-vn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lawgical-vn-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lawgical-vn/llms/lawgical-vn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawgical-vn-llms.txt
- group: agent
  href: https://artifacts.apis.io/lawgical-vn/mcp/lawgical-vn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawgical-vn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lawgical-vn/well-known/lawgical-vn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lawgical-vn-well-known.yml
- group: other
  href: https://artifacts.apis.io/lawgical-vn/hosts/lawgical-vn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawgical-vn-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://lawgical.vn/register
- group: start
  title: ''
  type: GettingStarted
  url: https://lawgical.vn/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/lawgical-vn/security/lawgical-vn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawgical-vn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawgical.vn/
- group: docs
  title: ''
  type: Documentation
  url: https://lawgical.vn/docs
- group: operate
  title: ''
  type: Support
  url: https://lawgical.vn/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawgical.vn/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawgical.vn/terms
coverage:
  detail: Documentation pages are served as a Next.js JavaScript app, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://lawgical.vn/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Lawgical provides AI‑enhanced access to Vietnamese legal texts, offering searchable statutes, regulations and court decisions. Users can query the platform via natural‑language prompts to retrieve up‑to‑date legal provisions, with examples for integrating the service into ChatGPT, Claude and other AI agents. The service emphasizes free daily usage, privacy‑focused data handling, and compliance with Vietnam’s data protection laws.
image: https://lawgical.vn/opengraph-image.png?5bec84ea5d6b7085
layout: provider
mcp_servers:
- description: Remote MCP server at legal.lawgical.vn requiring OAuth.
  name: Lawgical MCP Server
  slug: lawgical-vn-mcp-yml
modified: '2026-11-14'
name: Lawgical
nav: Providers
network: true
overview: 'Lawgical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Law, Artificial Intelligence, Legal Tech, and Vietnam.


  Lawgical''s developer surface includes authentication, signup flow, getting-started guide, documentation, support, and 9 more developer resources.'
plans:
- name: Lawgical Plans Pricing
  plan_count: 3
  slug: lawgical-vn-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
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
screenshot: https://apis.io/screenshots/lawgical-vn/lawgical-vn-2026-12-08T224034.png
security:
- kind: authentication
  name: Lawgical Authentication
  slug: lawgical-vn-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lawgical Domain Security
  slug: lawgical-vn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lawgical-vn
tags:
- Law
- Artificial Intelligence
- Legal Tech
- Vietnam
website: https://lawgical.vn/
---
