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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Backend API behind the @sammy-labs/sammy-three React SDK for screen-aware voice AI agents. The docs give https://api.sammylabs.com as the SDK's default baseUrl and name endpoints under /api/v1/sammy-t
  name: SAMMY Labs API
  slug: sammy-labs-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/sammy-labs/changelog/sammy-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sammy-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/sammy-labs/conventions/sammy-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sammy-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sammy-labs/authentication/sammy-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sammy-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/sammy-labs/lifecycle/sammy-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sammy-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sammy-labs/errors/sammy-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sammy-labs-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/sammy-labs/llms/sammy-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sammy-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/sammy-labs/a2a/sammy-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sammy-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sammy-labs/mcp/sammy-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sammy-labs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sammy-labs/well-known/sammy-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sammy-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/sammy-labs/well-known/sammy-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sammy-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/sammy-labs/hosts/sammy-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sammy-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/sammy-labs/integrations/sammy-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sammy-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sammy-labs/vendors/sammy-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sammy-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/sammy-labs/packages/sammy-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/sammy-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/sammy-labs/packages/sammy-labs-packages.yml
  title: ''
  type: Packages
  url: packages/sammy-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/sammy-labs/security/sammy-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sammy-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sammy-labs/security/sammy-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sammy-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sammylabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sammylabs.com/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sammylabs.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sammylabs.com/changelog
- group: auth
  title: ''
  type: Security
  url: https://www.sammylabs.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sammylabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sammylabs.com/privacy-policy
created: '2026-12-23'
description: SAMMY Labs (Sammy Labs, Inc., a Delaware corporation, and Sammy Labs Ltd in England and Wales; backed by Y Combinator) builds deterministic, interpretable legal and compliance AI. SAMMY compiles regulatory statutes and a customer's operating procedures into legal engines that audit accounts, file regulator-ready reports and keep systems compliant, with a sovereign deployment offering for regulators and supervisors. Its developer documentation at docs.sammylabs.com covers the @sammy-labs/sammy-three npm package, a React SDK for building screen-aware AI agents with real-time voice conversation, screen capture, context management, tools, MCP integration and observability.
image: https://www.sammylabs.com/opengraph-image?aebee5a60a18b57d
layout: provider
mcp_servers:
- description: 'Hosted documentation MCP server for docs.sammylabs.com (Mintlify-hosted docs site). It provides search and read-only retrieval over the public SAMMY Labs Docs pages plus a docs-feedback tool. It is a '
  name: SAMMY Labs Docs MCP Server
  slug: sammy-labs-docs-mcp-server
modified: '2026-12-23'
name: SAMMY Labs
nav: Providers
network: true
overview: 'SAMMY Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Compliance, Legal Tech, and RegTech.


  SAMMY Labs'' developer surface includes changelog, authentication, documentation, getting-started guide, and 20 more developer resources.'
plans:
- name: SAMMY Labs Plans Pricing
  plan_count: 0
  slug: sammy-labs-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: SAMMY Labs Rate Limits
  slug: sammy-labs-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 23.8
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
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SAMMY Labs Authentication
  slug: sammy-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SAMMY Labs Domain Security
  slug: sammy-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAMMY Labs Vulnerability Disclosure
  slug: sammy-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sammy-labs
tags:
- Company
- Artificial Intelligence
- Compliance
- Legal Tech
- RegTech
- AI Agents
- SDK
website: https://www.sammylabs.com
---
