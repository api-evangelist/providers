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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant order a DJ set for harmonic mixing from keys and BPMs, return the keys compatible with a key, quote the credit cost of '
  name: AIMusicAnalyzer.io MCP Server
  slug: aimusicanalyzer-io-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aimusicanalyzer-io/plans/aimusicanalyzer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicanalyzer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimusicanalyzer-io/conventions/aimusicanalyzer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimusicanalyzer-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-io/authentication/aimusicanalyzer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimusicanalyzer-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-io/scopes/aimusicanalyzer-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimusicanalyzer-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aimusicanalyzer-io/conformance/aimusicanalyzer-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimusicanalyzer-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-io/llms/aimusicanalyzer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicanalyzer-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-io/mcp/aimusicanalyzer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aimusicanalyzer-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-io/well-known/aimusicanalyzer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimusicanalyzer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimusicanalyzer-io/hosts/aimusicanalyzer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimusicanalyzer-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aimusicanalyzer-io/integrations/aimusicanalyzer-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aimusicanalyzer-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aimusicanalyzer-io/vendors/aimusicanalyzer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimusicanalyzer-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-io/security/aimusicanalyzer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicanalyzer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicanalyzer.io
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicanalyzer.io/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicanalyzer.io/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicanalyzer.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://aimusicanalyzer.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicanalyzer.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicanalyzer.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aimusicanalyzer.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://aimusicanalyzer.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aimusicanalyzer.io/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimusicanalyzer.io/mcp
  - status: 200
    url: https://aimusicanalyzer.io
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AIMusicAnalyzer.io is a browser-based harmonic mixing set planner for DJs: it reads the key (Camelot and Open Key), BPM and an energy level for every track on the user''s device and orders a crate into a set around the Camelot wheel. Paid credit-based AI extras run server-side on an uploaded track (AI cue points exported to rekordbox, DJ stems, six stems, set prep). It publishes a remote MCP server at https://aimusicanalyzer.io/mcp, protected by OAuth 2.1, that lets AI assistants plan sets from keys and BPMs, look up compatible keys, quote AI extras and read finished results, plus an llms.txt and Markdown twins of every page.'
image: https://aimusicanalyzer.io/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aimusicanalyzer.io requiring OAuth; 9 tools listed.
  name: AIMusicAnalyzer.io MCP server
  slug: io-aimusicanalyzer-mcp
modified: '2026-12-24'
name: AIMusicAnalyzer.io
nav: Providers
network: true
overview: 'AIMusicAnalyzer.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, DJ, Audio Analysis, and Artificial Intelligence.


  AIMusicAnalyzer.io''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: AIMusicAnalyzer.io Plans Pricing
  plan_count: 10
  slug: aimusicanalyzer-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: AIMusicAnalyzer.io Rate Limits
  slug: aimusicanalyzer-io-rate-limits
scopes:
- name: AIMusicAnalyzer.io Scopes
  scope_count: 4
  slug: aimusicanalyzer-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 25.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIMusicAnalyzer.io Authentication
  slug: aimusicanalyzer-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIMusicAnalyzer.io Domain Security
  slug: aimusicanalyzer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimusicanalyzer-io
tags:
- Company
- Music
- DJ
- Audio Analysis
- Artificial Intelligence
- MCP
- Harmonic Mixing
website: https://aimusicanalyzer.io
---
