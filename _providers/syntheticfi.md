---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP Model Context Protocol server behind the SyntheticFi Agent plugin and connector. Registered advisors sign in with OAuth 2.0 (Clerk) and read their clients'' box-spread borrowing:'
  name: SyntheticFi MCP Server
  slug: syntheticfi-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/syntheticfi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/syntheticfi/conventions/syntheticfi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syntheticfi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/syntheticfi/scopes/syntheticfi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/syntheticfi-scopes.yml
- group: design
  href: https://artifacts.apis.io/syntheticfi/conformance/syntheticfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syntheticfi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/syntheticfi/llms/syntheticfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntheticfi-llms.txt
- group: agent
  href: https://artifacts.apis.io/syntheticfi/well-known/syntheticfi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntheticfi-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntheticfi/hosts/syntheticfi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/syntheticfi-hosts.yml
- group: build
  href: https://artifacts.apis.io/syntheticfi/integrations/syntheticfi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/syntheticfi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/syntheticfi/vendors/syntheticfi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/syntheticfi-vendors.yml
- group: build
  href: https://artifacts.apis.io/syntheticfi/packages/syntheticfi-packages.yml
  title: ''
  type: SDKs
  url: packages/syntheticfi-packages.yml
- group: build
  href: https://artifacts.apis.io/syntheticfi/packages/syntheticfi-packages.yml
  title: ''
  type: Packages
  url: packages/syntheticfi-packages.yml
- group: auth
  href: https://artifacts.apis.io/syntheticfi/security/syntheticfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntheticfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syntheticfi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.syntheticfi.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.syntheticfi-ria.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syntheticfi.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syntheticfi.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.syntheticfi.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syntheticfi
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/syntheticfi/plugins/blob/main/syntheticfi/README.md
created: '2026-12-23'
description: 'SyntheticFi (SyntheticFi LLC, an SEC-registered investment adviser in San Francisco, backed by Y Combinator) brings box-spread securities-backed borrowing to independent registered investment advisors and their clients, offering floating and fixed-rate liquidity against investment portfolios. Its developer-facing surface is the SyntheticFi Agent: a remote, OAuth-protected, read-only MCP connector and plugin for Claude, ChatGPT and Codex that lets advisors read client borrowing, collateral, rates, margin cushion and upcoming expirations.'
image: https://framerusercontent.com/images/NLDKUjYdKTbc23nT4PoRGsko60.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.syntheticfi-ria.com over streamable HTTP requiring OAuth; 11 tools listed.
  name: SyntheticFi MCP Server
  slug: syntheticfi
modified: '2026-12-24'
name: SyntheticFi
nav: Providers
network: true
overview: 'SyntheticFi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Securities-Based Lending, and Box Spreads.


  SyntheticFi''s developer surface includes engineering blog, support, documentation, and 17 more developer resources.'
plans:
- name: SyntheticFi Plans Pricing
  plan_count: 0
  slug: syntheticfi-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: SyntheticFi Rate Limits
  slug: syntheticfi-rate-limits
scopes:
- name: SyntheticFi Scopes
  scope_count: 3
  slug: syntheticfi-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SyntheticFi Authentication
  slug: syntheticfi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SyntheticFi Domain Security
  slug: syntheticfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syntheticfi
tags:
- Company
- Fintech
- Lending
- Securities-Based Lending
- Box Spreads
- Wealth Management
- RIA
- MCP
website: https://www.syntheticfi.com/
---
