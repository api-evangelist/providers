---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API that accepts a recipe JSON (prompt or genre preset, length, BPM, key, time signature, seed, model) at /api/v1/songs and generates instrumental takes on ACE-Step 1.5 or Stable Audio 2.5, spend
  name: producera.im Songs API
  slug: producera-im-songs-api
- description: Remote MCP server (Streamable HTTP) at https://producera.im/mcp that lets AI assistants such as Claude, ChatGPT, Cursor or VS Code make instrumental beats from the same recipe JSON with the user's cre
  name: producera.im MCP Server
  slug: producera-im-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/producera-im/plans/producera-im-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/producera-im-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/producera-im/conventions/producera-im-conventions.yml
  title: ''
  type: Conventions
  url: conventions/producera-im-conventions.yml
- group: auth
  href: https://artifacts.apis.io/producera-im/authentication/producera-im-authentication.yml
  title: ''
  type: Authentication
  url: authentication/producera-im-authentication.yml
- group: auth
  href: https://artifacts.apis.io/producera-im/scopes/producera-im-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/producera-im-scopes.yml
- group: design
  href: https://artifacts.apis.io/producera-im/lifecycle/producera-im-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/producera-im-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/producera-im/errors/producera-im-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/producera-im-error-codes.yml
- group: design
  href: https://artifacts.apis.io/producera-im/conformance/producera-im-conformance.yml
  title: ''
  type: Conformance
  url: conformance/producera-im-conformance.yml
- group: agent
  href: https://artifacts.apis.io/producera-im/llms/producera-im-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/producera-im-llms.txt
- group: agent
  href: https://artifacts.apis.io/producera-im/mcp/producera-im-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/producera-im-mcp.yml
- group: agent
  href: https://artifacts.apis.io/producera-im/well-known/producera-im-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/producera-im-well-known.yml
- group: other
  href: https://artifacts.apis.io/producera-im/hosts/producera-im-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/producera-im-hosts.yml
- group: build
  href: https://artifacts.apis.io/producera-im/integrations/producera-im-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/producera-im-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/producera-im/vendors/producera-im-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/producera-im-vendors.yml
- group: auth
  href: https://artifacts.apis.io/producera-im/security/producera-im-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/producera-im-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://producera.im
- group: docs
  title: ''
  type: Documentation
  url: https://producera.im/mcp-server
- group: agent
  title: ''
  type: LLMsTxt
  url: https://producera.im/llms.txt
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://producera.im/llms-full.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://producera.im/create
- group: commercial
  title: ''
  type: Pricing
  url: https://producera.im/pricing
- group: operate
  title: ''
  type: Support
  url: https://producera.im/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://producera.im/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://producera.im/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://producera.im/acceptable-use
- group: other
  title: ''
  type: RefundPolicy
  url: https://producera.im/refund-policy
created: '2026-12-24'
description: 'producera.im is an independent web studio for generating instrumental music (beats and instrumentals, no vocals) from an editable recipe: a genre preset or text description plus length, BPM, key, time signature and seed. A producer chat edits the recipe in plain words and each change runs as a new take on a version strip. Audio is generated by third-party models, ACE-Step 1.5 (ACE Studio & StepFun) and Stable Audio 2.5 (Stability AI); producera.im supplies the recipe, versioning, loop tools, stem split and credit billing layer. The same recipe JSON is accepted by a REST API at /api/v1/songs and a remote MCP server at /mcp, authenticated with OAuth or a Bearer API key.'
image: https://producera.im/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server for generating instrumental takes from a recipe (prompt or genre preset, length, BPM, key, time signature, seed, engine) on the account's credits. Audio is generated by third-party m
  name: producera.im MCP Server
  slug: producera-im-mcp-server
modified: '2026-12-24'
name: producera.im
nav: Providers
network: true
overview: 'producera.im is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, AI Music Generation, Audio, and Instrumentals.


  producera.im''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 20 more developer resources.'
plans:
- name: producera.im Plans Pricing
  plan_count: 10
  slug: producera-im-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: producera.im Rate Limits
  slug: producera-im-rate-limits
scopes:
- name: producera.im Scopes
  scope_count: 4
  slug: producera-im-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: producera.im Authentication
  slug: producera-im-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: producera.im Domain Security
  slug: producera-im-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: producera-im
tags:
- Company
- Music
- AI Music Generation
- Audio
- Instrumentals
- Beat Making
- MCP
- REST API
website: https://producera.im
---
