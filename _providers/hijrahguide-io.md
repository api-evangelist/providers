---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, read-only remote MCP server (Streamable HTTP, no sign-in, no API key) that lets AI assistants search, fetch, compare and rank Hijrah Guide cities by Hijrah Score and dimension scores, with links
  name: Hijrah Guide MCP Server
  slug: hijrah-guide-mcp-server
- description: Every published city's Hijrah Score and dimension scores, budget, coordinates and report URL as downloadable JSON and CSV, licensed CC BY 4.0 with attribution to Hijrah Guide.
  name: Hijrah Guide Open Data
  slug: hijrah-guide-open-data
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hijrahguide-io/plans/hijrahguide-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hijrahguide-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hijrahguide-io/changelog/hijrahguide-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hijrahguide-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hijrahguide-io/conventions/hijrahguide-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hijrahguide-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hijrahguide-io/authentication/hijrahguide-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hijrahguide-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hijrahguide-io/lifecycle/hijrahguide-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hijrahguide-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hijrahguide-io/conformance/hijrahguide-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hijrahguide-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hijrahguide-io/llms/hijrahguide-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hijrahguide-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hijrahguide-io/mcp/hijrahguide-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hijrahguide-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hijrahguide-io/well-known/hijrahguide-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hijrahguide-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hijrahguide-io/hosts/hijrahguide-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hijrahguide-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hijrahguide-io/security/hijrahguide-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hijrahguide-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hijrahguide.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hijrahguide.io/data
- group: company
  title: ''
  type: About
  url: https://hijrahguide.io/about
- group: operate
  title: ''
  type: Support
  url: https://hijrahguide.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://hijrahguide.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://hijrahguide.io/signup
- group: start
  title: ''
  type: Login
  url: https://hijrahguide.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hijrahguide.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hijrahguide.io/privacy
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hijrahguide.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://hijrahguide.io/privacy
created: '2026-12-25'
description: Hijrah Guide publishes researched reports on cities where Muslim families consider making Hijrah, scoring each city out of 10 across dimensions from Islamic environment and civic freedom to cost of living, safety, schooling and residency. It is run by Paragon Systems B.V. and exposes its scores as CC BY 4.0 open data (JSON and CSV), a free read-only remote MCP server for AI assistants, an RFC 9727 API catalog and an llms.txt index.
image: https://hijrahguide.io/og/page/home?v=1
layout: provider
mcp_servers:
- description: Remote MCP server at hijrahguide.io over streamable HTTP; 4 tools listed.
  name: Hijrah Guide MCP Server
  slug: hijrah-guide
modified: '2026-12-25'
name: Hijrah Guide
nav: Providers
network: true
overview: 'Hijrah Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Relocation, Muslim, Cities, and Open Data.


  Hijrah Guide''s developer surface includes changelog, authentication, documentation, support, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Hijrah Guide Plans Pricing
  plan_count: 2
  slug: hijrahguide-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Hijrah Guide Rate Limits
  slug: hijrahguide-io-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hijrah Guide Authentication
  slug: hijrahguide-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hijrah Guide Domain Security
  slug: hijrahguide-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hijrahguide-io
tags:
- Company
- Relocation
- Muslim
- Cities
- Open Data
- MCP
- Travel
- Rankings
website: https://hijrahguide.io/
---
