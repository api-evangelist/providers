---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NanoParse Agentic Access
  operation_count: 1
  slug: nanoparse-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Web parsing service converting URLs to clean Markdown with Litmus signals.
  name: NanoParse API
  slug: nanoparse-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/nanoparse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nanoparse/conventions/nanoparse-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nanoparse-conventions.yml
- group: design
  href: https://artifacts.apis.io/nanoparse/conventions/nanoparse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nanoparse-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nanoparse/authentication/nanoparse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nanoparse-authentication.yml
- group: build
  href: https://artifacts.apis.io/nanoparse/integrations/nanoparse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nanoparse-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/nanoparse/agentic-access/nanoparse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nanoparse-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nanoparse/rules/nanoparse-rules.yml
  title: ''
  type: Spectral
  url: rules/nanoparse-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://nanoparse.app/privacy
- group: design
  href: https://artifacts.apis.io/nanoparse/errors/nanoparse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nanoparse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nanoparse/conformance/nanoparse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanoparse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanoparse/llms/nanoparse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanoparse-llms.txt
- group: other
  href: https://artifacts.apis.io/nanoparse/a2a/nanoparse-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nanoparse-a2a.yml
- group: build
  href: https://artifacts.apis.io/nanoparse/mcp/nanoparse-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nanoparse-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nanoparse/mcp/nanoparse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nanoparse-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nanoparse/well-known/nanoparse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nanoparse-security.txt
- group: agent
  href: https://artifacts.apis.io/nanoparse/well-known/nanoparse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nanoparse-well-known.yml
- group: other
  href: https://artifacts.apis.io/nanoparse/hosts/nanoparse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanoparse-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanoparse/vendors/nanoparse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanoparse-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nanoparse/security/nanoparse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nanoparse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nanoparse/security/nanoparse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanoparse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanoparse.app
- group: docs
  title: ''
  type: Documentation
  url: https://nanoparse.app/quickstart
- group: company
  title: ''
  type: Blog
  url: https://nanoparse.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanoparse.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanoparse.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://nanoparse.app/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nanoparse-dev
- group: commercial
  href: https://artifacts.apis.io/nanoparse/terms/nanoparse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nanoparse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nanoparse/privacy/nanoparse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanoparse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanoparse/eligibility/nanoparse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanoparse-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nanoparse-dev/nanoparse-mcp
created: '2026-10-15'
description: NanoParse provides a web parsing service that transforms any URL into clean, structured Markdown while delivering twenty deterministic trust signals about the page content. The platform targets AI agents and developers who need reliable, citation‑ready data, offering a pay‑per‑use model at $0.002 per parse paid in USDC on Base, with a free tier of ten parses. Features include Litmus scoring for content freshness and authority, quick‑start guides, comprehensive documentation, and a regularly updated blog that outlines new capabilities and pricing.
image: https://nanoparse.app/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at nanoparse.app.
  name: NanoParse MCP Server
  slug: nanoparse-mcp-yml
modified: '2026-10-15'
name: NanoParse
nav: Providers
network: true
overview: 'NanoParse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Parsing, AI Agents, Markdown Conversion, Litmus Scoring, and Crypto Payments.


  The NanoParse catalog on APIs.io includes 1 Spectral governance ruleset.


  NanoParse''s developer surface includes authentication, documentation, engineering blog, API reference, and 27 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: NanoParse API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: nanoparse-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 21.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanoparse/nanoparse-2026-11-03T135955.png
security:
- kind: authentication
  name: NanoParse Authentication
  slug: nanoparse-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NanoParse Domain Security
  slug: nanoparse-domain-security
  summary_line: DNSSEC
- kind: vulnerability-disclosure
  name: NanoParse Vulnerability Disclosure
  slug: nanoparse-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nanoparse
tags:
- Web Parsing
- AI Agents
- Markdown Conversion
- Litmus Scoring
- Crypto Payments
website: https://nanoparse.app
---
