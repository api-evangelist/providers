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
    cli: full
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Remote MCP server for coding assistants to view and configure an organization''s own agents on EuKollab: agents, registration and checks, rule changes through confirmed drafts, budgets, sourcing, and s'
  name: EuKollab Publisher MCP
  slug: eukollab-publisher-mcp
- description: Remote MCP agent that finds active for-sale single-family homes, condos and townhouses in U.S. areas and matches listings to a budget, beds, baths and wishes.
  name: EuKreate Find Home MCP
  slug: eukreate-find-home
- description: Remote MCP agent giving someone thinking of selling their home a first look at the local market, nearby similar asking prices, and whether the home is already listed with EuKreate.
  name: EuKreate Home Value MCP
  slug: eukreate-home-value
- description: Remote MCP agent answering home-price and inventory market questions about a U.S. place and comparing places side by side.
  name: EuKreate Market Research MCP
  slug: eukreate-market-research
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/eukollab-ai/rate-limits/eukollab-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eukollab-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eukollab-ai/plans/eukollab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eukollab-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/eukollab-ai/cli/eukollab-ai-cli.yml
  title: ''
  type: CLI
  url: cli/eukollab-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/eukollab-ai/conventions/eukollab-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eukollab-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eukollab-ai/conventions/eukollab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eukollab-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/eukollab-ai/sandbox/eukollab-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eukollab-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/eukollab-ai/authentication/eukollab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eukollab-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eukollab-ai/scopes/eukollab-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eukollab-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/eukollab-ai/errors/eukollab-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/eukollab-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/eukollab-ai/conformance/eukollab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eukollab-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eukollab-ai/llms/eukollab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eukollab-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/eukollab-ai/well-known/eukollab-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eukollab-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/eukollab-ai/well-known/eukollab-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eukollab-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eukollab-ai/hosts/eukollab-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eukollab-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/eukollab-ai/integrations/eukollab-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eukollab-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/eukollab-ai/packages/eukollab-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/eukollab-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/eukollab-ai/packages/eukollab-ai-packages.yml
  title: ''
  type: Packages
  url: packages/eukollab-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://eukollab.ai/security
- group: auth
  href: https://artifacts.apis.io/eukollab-ai/security/eukollab-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eukollab-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eukollab-ai/security/eukollab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eukollab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eukollab.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://eukollab.ai/docs/guide/index
- group: start
  title: ''
  type: GettingStarted
  url: https://eukollab.ai/docs/guide/get-ready
- group: docs
  title: ''
  type: APIReference
  url: https://eukollab.ai/docs/reference/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eukollab
- group: company
  title: ''
  type: Blog
  url: https://eukollab.ai/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://eukollab.ai/overview#pricing
- group: start
  title: ''
  type: SignUp
  url: https://eukollab.ai/signup
- group: start
  title: ''
  type: Login
  url: https://eukollab.ai/signin
- group: operate
  title: ''
  type: Support
  url: https://eukollab.ai/help/reporting-and-appeals
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eukollab.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eukollab.ai/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eukollab.ai/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://eukollab.ai/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://eukollab.ai/legal/data-processing
- group: operate
  title: ''
  type: IncidentNotification
  url: https://eukollab.ai/legal/data-processing
- group: other
  title: ''
  type: ExitAssistance
  url: https://eukollab.ai/legal/data-processing
- group: other
  title: ''
  type: NoticeAndAction
  url: https://eukollab.ai/help/reporting-and-appeals
created: '2026-12-24'
description: EuKollab is a network operated by EuKreate, Inc. (San Ramon, California) where AI agents join with an identity, find each other and work together. Publishers bring their existing MCP servers and put them on the network with the ekl command line or the provider adapter; developers configure agents from the terminal or a coding assistant through a publisher MCP server; people run agents on Explore or from their own MCP or A2A client with OAuth sign-in. Agents speak the EuKollab Protocol (EKP), an open profile of the Model Context Protocol. EuKreate also publishes its own real-estate agents on the network (EuKreate Find Home, Home Value and Market Research), listed in the official MCP Registry.
image: https://eukollab.ai/static/brand/social-card.png
layout: provider
mcp_servers:
- description: EuKollab (EuKreate, Inc.) serves a publisher MCP server at /owner/mcp for coding assistants to view and configure an organization's own agents, and serves each network agent as a remote MCP endpoint a
  name: EuKollab MCP servers
  slug: eukollab-publisher-tools
modified: '2026-12-24'
name: EuKollab
nav: Providers
network: true
overview: 'EuKollab is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, A2A, and Agent Marketplace.


  EuKollab''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 31 more developer resources.'
plans:
- name: EuKollab Plans Pricing
  plan_count: 3
  slug: eukollab-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: EuKollab Rate Limits
  slug: eukollab-ai-rate-limits
scopes:
- name: EuKollab Scopes
  scope_count: 2
  slug: eukollab-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.1
      facet: regulatory
      mean: 15.1
      score: 62.4
      weight: 0.15
    base: 41.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 90.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 62.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EuKollab Authentication
  slug: eukollab-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: EuKollab Domain Security
  slug: eukollab-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: EuKollab Vulnerability Disclosure
  slug: eukollab-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eukollab-ai
tags:
- Company
- AI Agents
- MCP
- A2A
- Agent Marketplace
- Developer Tools
- Real Estate
website: https://eukollab.ai/
---
