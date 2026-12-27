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
  - sandbox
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Signed-in remote MCP server that lets Claude or any MCP client work from a restaurant group''s live Excellent data: read events, leads, invoices, rooms, schedules and reports; stage drafts in review qu'
  name: Excellent MCP Connector
  slug: excellent-mcp-connector
- description: 'Free, no-login remote MCP server: answers how to do something in Excellent from its own help text, searches its published feature, comparison and blog pages, finds venues that accept inquiries from as'
  name: Excellent Reference MCP (free)
  slug: excellent-reference-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/beexcellent-ai/rate-limits/beexcellent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beexcellent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beexcellent-ai/plans/beexcellent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beexcellent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beexcellent-ai/conventions/beexcellent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beexcellent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/beexcellent-ai/conventions/beexcellent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beexcellent-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/beexcellent-ai/sandbox/beexcellent-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beexcellent-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/beexcellent-ai/authentication/beexcellent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beexcellent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beexcellent-ai/scopes/beexcellent-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beexcellent-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/beexcellent-ai/errors/beexcellent-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/beexcellent-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/beexcellent-ai/conformance/beexcellent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beexcellent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beexcellent-ai/llms/beexcellent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beexcellent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/beexcellent-ai/mcp/beexcellent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beexcellent-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/beexcellent-ai/well-known/beexcellent-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beexcellent-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/beexcellent-ai/well-known/beexcellent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beexcellent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/beexcellent-ai/hosts/beexcellent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beexcellent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/beexcellent-ai/integrations/beexcellent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/beexcellent-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beexcellent-ai/vendors/beexcellent-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/beexcellent-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://beexcellent.ai/security
- group: auth
  href: https://artifacts.apis.io/beexcellent-ai/security/beexcellent-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beexcellent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beexcellent-ai/security/beexcellent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beexcellent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beexcellent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://beexcellent.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://beexcellent.ai/claude
- group: company
  title: ''
  type: Blog
  url: https://beexcellent.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://beexcellent.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://beexcellent.ai/signup
- group: start
  title: ''
  type: Login
  url: https://beexcellent.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beexcellent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beexcellent.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://beexcellent.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://beexcellent.ai/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://beexcellent.ai/terms
- group: other
  title: ''
  type: DataResidency
  url: https://beexcellent.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://beexcellent.ai/api/mcp
  - status: 200
    url: https://beexcellent.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Excellent (operated by Excellent AI LLC, Glendale, Arizona) is the operating platform for high-end restaurant groups: private dining and events (proposals, e-signed contracts, deposits, banquet event orders), staff training (Craft), social marketing and investor relations, run across every location from one place. Its machine surface is the Model Context Protocol: a signed-in, OAuth 2.1 MCP connector that reads, drafts and makes undoable changes to a restaurant group''s live data, and a free no-login reference MCP server that answers how Excellent works and lets assistants find venues and send private-event inquiries.'
image: https://beexcellent.ai/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at beexcellent.ai requiring OAuth; 113 tools listed.
  name: Excellent MCP servers
  slug: excellent-mcp-servers
modified: '2026-12-24'
name: Excellent
nav: Providers
network: true
overview: 'Excellent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Event, and Private Dining.


  Excellent''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Excellent Plans Pricing
  plan_count: 2
  slug: beexcellent-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Excellent Rate Limits
  slug: beexcellent-ai-rate-limits
scopes:
- name: Excellent Scopes
  scope_count: 3
  slug: beexcellent-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Excellent Authentication
  slug: beexcellent-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Excellent Domain Security
  slug: beexcellent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Excellent Vulnerability Disclosure
  slug: beexcellent-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: beexcellent-ai
tags:
- Company
- Restaurant
- Hospitality
- Event
- Private Dining
- Staff Training
- MCP
- Artificial Intelligence
- Software-as-a-Service
website: https://beexcellent.ai/
---
