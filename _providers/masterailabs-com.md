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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 4
  name: Master AI Labs Agentic Access
  operation_count: 51
  slug: masterailabs-com-agentic-access
  summary_line: 51 operations · 44 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP, no sign-in) for the agentic store: read-only store facts, services, prices, rules and payment steps, search and fetch, plus write tools to submit a buy-now or sourc'
  name: Master AI Labs Store MCP Server
  slug: store-mcp
- baseURL: https://masterailabs.com
  baseurl_source: declared
  description: The Agents.json API from Master AI Labs, for agents.json.
  name: Master AI Labs Agents.json API
  slug: masterailabs-com-agents-json-api
- baseURL: https://masterailabs.com
  baseurl_source: declared
  description: The Mcp API from Master AI Labs, for mcp.
  name: Master AI Labs MCP API
  slug: masterailabs-com-mcp-api
- baseURL: https://masterailabs.com
  baseurl_source: declared
  description: The paid tools API from Master AI Labs, for paid tools.
  name: Master AI Labs paid tools API
  slug: masterailabs-com-paid-tools-api
- baseURL: https://masterailabs.com
  baseurl_source: declared
  description: The Store API from Master AI Labs, for store.
  name: Master AI Labs Store API
  slug: masterailabs-com-store-api
- baseURL: https://masterailabs.com
  baseurl_source: declared
  description: The X402 API from Master AI Labs, for x402.
  name: Master AI Labs X402 API
  slug: masterailabs-com-x402-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/masterailabs-com/agentic-access/masterailabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/masterailabs-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/masterailabs-com/rate-limits/masterailabs-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/masterailabs-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/masterailabs-com/plans/masterailabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/masterailabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/rules/masterailabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/masterailabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/vocabulary/masterailabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masterailabs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/masterailabs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/masterailabs-com/changelog/masterailabs-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/masterailabs-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/conventions/masterailabs-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/masterailabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/conventions/masterailabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/masterailabs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/masterailabs-com/security/masterailabs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/masterailabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/masterailabs-com/authentication/masterailabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/masterailabs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/lifecycle/masterailabs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/masterailabs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/errors/masterailabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/masterailabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/masterailabs-com/conformance/masterailabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masterailabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/masterailabs-com/llms/masterailabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masterailabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/masterailabs-com/a2a/masterailabs-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/masterailabs-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/masterailabs-com/mcp/masterailabs-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/masterailabs-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/masterailabs-com/mcp/masterailabs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/masterailabs-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/masterailabs-com/well-known/masterailabs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/masterailabs-com-security.txt
- group: agent
  href: https://artifacts.apis.io/masterailabs-com/well-known/masterailabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masterailabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/masterailabs-com/hosts/masterailabs-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/masterailabs-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/masterailabs-com/integrations/masterailabs-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/masterailabs-com-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://masterailabs.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/masterailabs-com/security/masterailabs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/masterailabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/masterailabs-com/security/masterailabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masterailabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masterailabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://masterailabs.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://masterailabs.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://masterailabs.com/rss.xml
- group: start
  title: ''
  type: GettingStarted
  url: https://masterailabs.com/academy/signup?lang=en&plan=dify
- group: start
  title: ''
  type: SignUp
  url: https://masterailabs.com/academy/signup?lang=en
- group: start
  title: ''
  type: Login
  url: https://masterailabs.com/academy/login
- group: operate
  title: ''
  type: Support
  url: https://masterailabs.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://masterailabs.com/store
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/masterailabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://masterailabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masterailabs.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://masterailabs.com/store-updates.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://masterailabs.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://masterailabs.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://masterailabs.com/privacy
created: '2026-12-23'
description: 'Master AI Labs is a small US business (Florida) that teaches business owners automation and systems (the Talk & Build class, the Community membership and Done for You builds) and runs the Master AI Labs Agentic Store: fixed-price services, custom product sourcing (Find it for me) and instant pay-per-call web, domain, e-mail, crypto and company-data tools sold to people and software agents. Agents reach the store through a public OpenAPI-described HTTP order door, a no-sign-in remote MCP server, an A2A agent card and agents.json, and pay in USDC over x402 (Base or Solana), from prepaid store credits, or by bank transfer. It also runs Atlas Web, an AI website builder.'
image: https://masterailabs.com/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at masterailabs.com over streamable HTTP; 25 tools listed.
  name: Master AI Labs MCP Server
  slug: com-masterailabs-store
modified: '2026-12-23'
name: Master AI Labs
nav: Providers
network: true
overview: 'Master AI Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents.json API, MCP API, paid tools API, and 3 more. Tagged areas include Company, Agentic Commerce, x402, MCP, and Payments.


  The Master AI Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Master AI Labs'' developer surface includes changelog, authentication, API reference, documentation, engineering blog, getting-started guide, signup flow, and 34 more developer resources.'
plans:
- name: Master AI Labs Plans Pricing
  plan_count: 7
  slug: masterailabs-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Master AI Labs Rate Limits
  slug: masterailabs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Master AI Labs API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 5
  slug: masterailabs-com-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 19.5
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 52.1
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Master AI Labs Authentication
  slug: masterailabs-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Master AI Labs Domain Security
  slug: masterailabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Master AI Labs Vulnerability Disclosure
  slug: masterailabs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: masterailabs-com-audit-a-website-x402
  slug: masterailabs-com-audit-a-website-x402
  url: https://artifacts.apis.io/masterailabs-com/skills/masterailabs-com-audit-a-website-x402.md
- name: masterailabs-com-buy-store-service
  slug: masterailabs-com-buy-store-service
  url: https://artifacts.apis.io/masterailabs-com/skills/masterailabs-com-buy-store-service.md
- name: masterailabs-com-pay-from-store-credits
  slug: masterailabs-com-pay-from-store-credits
  url: https://artifacts.apis.io/masterailabs-com/skills/masterailabs-com-pay-from-store-credits.md
- name: masterailabs-com-request-sourcing
  slug: masterailabs-com-request-sourcing
  url: https://artifacts.apis.io/masterailabs-com/skills/masterailabs-com-request-sourcing.md
slug: masterailabs-com
tags:
- Company
- Agentic Commerce
- x402
- MCP
- Payments
- USDC
- Small Business
- Automation
- A2A
website: https://masterailabs.com/
---
