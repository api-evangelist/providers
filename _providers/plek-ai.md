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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that exposes Plek private-equity workforce and value-creation analysis to AI agents, so an agent can ask questions and receive deterministic estimates and compare '
  name: Plek MCP Server
  slug: plek-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/plek-ai/conformance/plek-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plek-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/plek-ai/authentication/plek-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plek-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plek-ai/scopes/plek-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plek-ai-scopes.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plek.ai/security/
- group: agent
  href: https://artifacts.apis.io/plek-ai/well-known/plek-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plek-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plek-ai/hosts/plek-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plek-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://plek.ai/security/
- group: auth
  href: https://artifacts.apis.io/plek-ai/security/plek-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plek-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plek-ai/security/plek-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plek-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plek-ai/security/plek-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plek-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plek.ai/
- group: operate
  title: ''
  type: Support
  url: https://plek.ai/help/
- group: start
  title: ''
  type: Login
  url: https://plek.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plek.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plek.ai/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plek-ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plek.ai/help/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://plek.ai/privacy/
created: '2026-12-23'
description: Plek (Plek Inc., plek.ai) is a Y Combinator-backed value creation analysis platform for private equity. Users upload an employee census and Plek maps every role to the work it does against a large job and task taxonomy, then models EBITDA levers such as spans and layers, senior-layer sizing, location footprint, compensation benchmarking and AI automation exposure, compares scenarios side by side and applies one taxonomy across a portfolio. Plek states that everything in the product is available to AI agents through a remote MCP server at mcp.plek.ai, protected by OAuth; it publishes no REST API reference, developer documentation or SDK.
image: https://plek.ai/static/landing/img/organization-intelligence-share.2de496c8ddc6.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plek.ai over streamable HTTP requiring OAuth.
  name: Plek MCP server
  slug: plek-mcp-server
modified: '2026-12-23'
name: Plek
nav: Providers
network: true
overview: 'Plek is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Workforce Analytics, Organizational Design, and Artificial Intelligence.


  Plek''s developer surface includes authentication, support, and 16 more developer resources.'
random_paper: 35
scopes:
- name: Plek Scopes
  scope_count: 1
  slug: plek-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.34
      facet: regulatory
      mean: 15.1
      score: 50.7
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plek Authentication
  slug: plek-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plek Domain Security
  slug: plek-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Plek Vulnerability Disclosure
  slug: plek-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Plek Trust Center
  slug: plek-ai-trust-center
  summary_line: SOC 2
slug: plek-ai
tags:
- Company
- Private Equity
- Workforce Analytics
- Organizational Design
- Artificial Intelligence
- Compensation Benchmarking
website: https://plek.ai/
---
