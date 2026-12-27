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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) for Pulsix Intelligence, answering questions about US properties, markets and sites for insurance, commercial real estate, permits and wage rates, capital markets, '
  name: Pulsix Intelligence MCP Server
  slug: pulsix-intelligence-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/pulsixai-io/rate-limits/pulsixai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pulsixai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pulsixai-io/plans/pulsixai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulsixai-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pulsixai-io/changelog/pulsixai-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pulsixai-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pulsixai-io/conventions/pulsixai-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pulsixai-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pulsixai-io/conventions/pulsixai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pulsixai-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://pulsixintelligence.ai/security
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/security/pulsixai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pulsixai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/authentication/pulsixai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pulsixai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/scopes/pulsixai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pulsixai-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pulsixintelligence.ai/status
- group: design
  href: https://artifacts.apis.io/pulsixai-io/lifecycle/pulsixai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pulsixai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pulsixai-io/errors/pulsixai-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pulsixai-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pulsixai-io/conformance/pulsixai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pulsixai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pulsixai-io/llms/pulsixai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulsixai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pulsixai-io/mcp/pulsixai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pulsixai-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/well-known/pulsixai-io-pulsixintelligence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pulsixai-io-pulsixintelligence-security.txt
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/well-known/pulsixai-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pulsixai-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/pulsixai-io/well-known/pulsixai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pulsixai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pulsixai-io/hosts/pulsixai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pulsixai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pulsixai-io/integrations/pulsixai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pulsixai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pulsixai-io/vendors/pulsixai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pulsixai-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pulsixai-io/security/pulsixai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulsixai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulsixai.io/
- group: other
  title: ''
  type: ProductPage
  url: https://pulsixintelligence.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pulsixai.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://pulsixintelligence.ai/developers
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.pulsixai.io/
- group: start
  title: ''
  type: Login
  url: https://app.pulsixai.io/
- group: company
  title: ''
  type: Blog
  url: https://pulsixai.io/insights
- group: company
  title: ''
  type: Newsroom
  url: https://pulsixai.io/news
- group: company
  title: ''
  type: About
  url: https://pulsixai.io/about
- group: operate
  title: ''
  type: Support
  url: mailto:admin@zebrixgroup.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pulsixai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulsixai.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pulsix-ai
- group: other
  title: ''
  type: X
  url: https://x.com/pulsixai
created: '2026-12-25'
description: Pulsix Intelligence is the property-intelligence product of Pulsix AI, the intelligence platform from Zebrix Group Inc. (a service-disabled veteran-owned HVAC and mechanical company in The Woodlands, Texas) covering buildings, homes, property and energy. Pulsix Intelligence answers questions about US properties, markets and sites with sourced results that list missing fields, and is exposed to AI assistants and agents as a remote MCP server over Streamable HTTP at mcp.pulsixai.io, with free preview tools and priced tools that take an API key or OAuth sign-in. Sibling products are Pulsix Sequence, Pulsix Home and Pulsix Energy.
image: https://pulsixai.io/brand/apple-touch-icon.png
json_schemas:
- name: Pulsixai Io Mcp Tools List
  property_count: 0
  slug: pulsixai-io-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pulsixai.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Pulsix Intelligence MCP Server
  slug: io-pulsixai-intelligence
modified: '2026-12-25'
name: Pulsix Intelligence
nav: Providers
network: true
overview: 'Pulsix Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Data, Real Estate, Commercial Buildings, and Energy.


  Pulsix Intelligence''s developer surface includes changelog, authentication, documentation, engineering blog, support, and 31 more developer resources.'
plans:
- name: Pulsix Intelligence Plans Pricing
  plan_count: 9
  slug: pulsixai-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Pulsix Intelligence Rate Limits
  slug: pulsixai-io-rate-limits
scopes:
- name: Pulsix Intelligence Scopes
  scope_count: 1
  slug: pulsixai-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.2
      score: 31.9
      weight: 0.15
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.4
    catalog_earned_first_party: 24.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 37.2
    discoverability: 86.7
    operational_transparency: 66.7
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pulsix Intelligence Authentication
  slug: pulsixai-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pulsix Intelligence Domain Security
  slug: pulsixai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pulsix Intelligence Vulnerability Disclosure
  slug: pulsixai-io-vulnerability-disclosure
  summary_line: contact published
slug: pulsixai-io
tags:
- Company
- Property Data
- Real Estate
- Commercial Buildings
- Energy
- MCP
- Artificial Intelligence
- Building Intelligence
website: https://pulsixai.io/
---
