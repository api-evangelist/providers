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
  - rate-limits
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant list AI-extra prices, quote the credits an extra or a batch would cost, find the Camelot and Open Key codes of a key an
  name: AIMusicAnalyzer.org MCP Server
  slug: aimusicanalyzer-org-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aimusicanalyzer-org/rate-limits/aimusicanalyzer-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aimusicanalyzer-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aimusicanalyzer-org/plans/aimusicanalyzer-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicanalyzer-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimusicanalyzer-org/conventions/aimusicanalyzer-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimusicanalyzer-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-org/authentication/aimusicanalyzer-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimusicanalyzer-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-org/scopes/aimusicanalyzer-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimusicanalyzer-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/aimusicanalyzer-org/conformance/aimusicanalyzer-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimusicanalyzer-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-org/llms/aimusicanalyzer-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicanalyzer-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-org/mcp/aimusicanalyzer-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aimusicanalyzer-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimusicanalyzer-org/well-known/aimusicanalyzer-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimusicanalyzer-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimusicanalyzer-org/hosts/aimusicanalyzer-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimusicanalyzer-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimusicanalyzer-org/vendors/aimusicanalyzer-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimusicanalyzer-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimusicanalyzer-org/security/aimusicanalyzer-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicanalyzer-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicanalyzer.org
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicanalyzer.org/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicanalyzer.org/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://aimusicanalyzer.org/create
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicanalyzer.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://aimusicanalyzer.org/support
- group: operate
  title: ''
  type: FAQ
  url: https://aimusicanalyzer.org/faq
- group: start
  title: ''
  type: SignUp
  url: https://aimusicanalyzer.org/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicanalyzer.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicanalyzer.org/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aimusicanalyzer.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aimusicanalyzer.org/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimusicanalyzer.org/mcp
  - status: 200
    url: https://aimusicanalyzer.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AIMusicAnalyzer.org is a browser-based music analysis service that finds the tempo (BPM) with a beat grid, the time signature, the key with a runner-up and confidence, Camelot and Open Key codes, and a chord timeline for any song, computed on the user's device with nothing uploaded. Paid AI extras (song sections, practice stems and timed lyrics) run on its servers for credits. For agents it publishes an llms.txt index, Markdown twins of every page, and a remote OAuth-protected MCP server that quotes AI extras, looks up compatible keys and reads a user's finished sections and lyrics.
image: https://aimusicanalyzer.org/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aimusicanalyzer.org over streamable HTTP requiring OAuth; 8 tools listed.
  name: AIMusicAnalyzer.org MCP server
  slug: aimusicanalyzer-org
modified: '2026-12-24'
name: AIMusicAnalyzer.org
nav: Providers
network: true
overview: 'AIMusicAnalyzer.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Audio Analysis, Artificial Intelligence, and DJ Tools.


  AIMusicAnalyzer.org''s developer surface includes authentication, documentation, getting-started guide, pricing, support, FAQ, signup flow, and 17 more developer resources.'
plans:
- name: AIMusicAnalyzer.org Plans Pricing
  plan_count: 6
  slug: aimusicanalyzer-org-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: AIMusicAnalyzer.org Rate Limits
  slug: aimusicanalyzer-org-rate-limits
scopes:
- name: AIMusicAnalyzer.org Scopes
  scope_count: 4
  slug: aimusicanalyzer-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIMusicAnalyzer.org Authentication
  slug: aimusicanalyzer-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AIMusicAnalyzer.org Domain Security
  slug: aimusicanalyzer-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimusicanalyzer-org
tags:
- Company
- Music
- Audio Analysis
- Artificial Intelligence
- DJ Tools
- MCP
- BPM Detection
- Key Detection
website: https://aimusicanalyzer.org
---
