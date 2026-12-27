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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'rondo (unified calendar) API keys let scripts read and write events and booking pages; keys are issued per calendar with read-only or write scope, sent as "Authorization: Bearer rondo_…", available on'
  name: rondo API
  slug: rondo-api
- description: OAuth-protected MCP endpoint for rondo, advertised by https://rond.koromo.io/.well-known/oauth-protected-resource; lets Claude, ChatGPT, Claude Code and Codex perform the same operations as the API.
  name: rondo MCP Server
  slug: rondo-mcp-server
- description: OAuth-protected MCP endpoint for Terasu (client deal rooms), advertised by its oauth-protected-resource document with scopes such as rooms:read/write, files, pages, messages and tasks.
  name: Terasu MCP Server
  slug: terasu-mcp-server
- description: OAuth-protected MCP endpoint for Workline, advertised by its oauth-protected-resource document, whose resource_documentation points at the Claude/ChatGPT connection guide.
  name: Workline MCP Server
  slug: workline-mcp-server
- description: OAuth-protected MCP endpoint (401 anonymously) for musubi AI CRM/MA; per its llms.txt, MCP tools read the customer ledger and create forms, segments, email drafts and workflows.
  name: musubi MCP Server
  slug: musubi-mcp-server
- description: OAuth-protected MCP endpoint for Nobori (landing-page builder), advertised by its oauth-protected-resource document; operable from Claude and ChatGPT on Lite and above.
  name: Nobori MCP Server
  slug: nobori-mcp-server
- description: OAuth-protected MCP endpoint for Tally, advertised by https://tally.koromo.io/.well-known/oauth-protected-resource.
  name: Tally MCP Server
  slug: tally-mcp-server
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/koromo-io/integrations/koromo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/koromo-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/koromo-io/plans/koromo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koromo-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/koromo-io/changelog/koromo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koromo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/koromo-io/conventions/koromo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koromo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/koromo-io/authentication/koromo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koromo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/koromo-io/scopes/koromo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/koromo-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/koromo-io/llms/koromo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koromo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/koromo-io/well-known/koromo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koromo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/koromo-io/hosts/koromo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/koromo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/koromo-io/vendors/koromo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/koromo-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://terasu.koromo.io/blog/cs-onboarding-dsr
- group: auth
  href: https://artifacts.apis.io/koromo-io/security/koromo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koromo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koromo.io/
- group: company
  title: ''
  type: Blog
  url: https://koromo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://koromo.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koromo.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://koromo.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://terasu.koromo.io/changelog
created: '2026-12-24'
description: 'koromo (衣株式会社) is a Japanese company that does contract development of new-business and line-of-business systems and AI strategy/adoption consulting, and builds and operates its own family of AI products: Terasu (customer deal rooms), Recall (Mac meeting transcription), rondo (unified calendars), musubi (AI CRM/MA), Shitami (AI website builder) and others. Several of its products expose MCP connectors so AI agents such as Claude Code or Codex can operate them directly.'
image: https://koromo.io/ja/opengraph-image?b34f1c0ede927241
layout: provider
modified: '2026-12-24'
name: koromo
nav: Providers
network: true
overview: 'koromo is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Software Development, Consulting, and CRM.


  koromo''s developer surface includes changelog, authentication, getting-started guide, engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: koromo Plans Pricing
  plan_count: 5
  slug: koromo-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: koromo Rate Limits
  slug: koromo-io-rate-limits
scopes:
- name: koromo Scopes
  scope_count: 21
  slug: koromo-io-scopes
  summary_line: 21 scopes
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 26.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 80.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: koromo Authentication
  slug: koromo-io-authentication
  summary_line: 8 schemes
- kind: domain-security
  name: koromo Domain Security
  slug: koromo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koromo-io
tags:
- Company
- Artificial Intelligence
- Software Development
- Consulting
- CRM
- MCP
- Software-as-a-Service
- Japan
website: https://koromo.io/
---
