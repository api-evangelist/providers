---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 1
  name: Partna Agentic Access
  operation_count: 72
  slug: partna-agentic-access
  summary_line: 72 operations · 42 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: account endpoints
  name: Partna Account API
  slug: partna-account-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: The Admin API from Partna, for admin.
  name: Partna Admin API
  slug: partna-admin-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: banks
  name: Partna Bank API
  slug: partna-bank-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: discount endpoints
  name: Partna Discount API
  slug: partna-discount-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: KYC endpoints
  name: Partna KYC API
  slug: partna-kyc-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: Multi-Factor Authentication endpoints
  name: Partna MFA API
  slug: partna-mfa-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: mock endpoints for testing
  name: Partna Mock API
  slug: partna-mock-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: pricing endpoints
  name: Partna Pricing API
  slug: partna-pricing-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: ramp endpoints
  name: Partna Ramp API
  slug: partna-ramp-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: rate endpoints
  name: Partna Rate API
  slug: partna-rate-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: The State API from Partna, for state.
  name: Partna State API
  slug: partna-state-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: supported assets and networks
  name: Partna Supported API
  slug: partna-supported-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: transfer endpoints
  name: Partna Transfer API
  slug: partna-transfer-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: user endpoints
  name: Partna User API
  slug: partna-user-api
- baseURL: https://api.getpartna.com/v4
  baseurl_source: declared
  description: The Users API from Partna, for users.
  name: Partna Users API
  slug: partna-users-api
artifact_total: 28
asyncapis:
- description: ''
  name: Partna Webhooks
  slug: partna-webhooks
common:
- group: build
  href: https://artifacts.apis.io/partna/mcp/partna-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/partna-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/partna/mcp/partna-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/partna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partna/agentic-access/partna-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/partna-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/partna/rules/partna-rules.yml
  title: ''
  type: Spectral
  url: rules/partna-rules.yml
- group: design
  href: https://artifacts.apis.io/partna/json-ld/partna-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/partna-context.jsonld
- group: design
  href: https://artifacts.apis.io/partna/vocabulary/partna-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partna-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/partna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/partna/asyncapi/partna-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/partna-webhooks.yml
- group: design
  href: https://artifacts.apis.io/partna/data-model/partna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partna-data-model.yml
- group: design
  href: https://artifacts.apis.io/partna/conventions/partna-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/partna-conventions.yml
- group: design
  href: https://artifacts.apis.io/partna/conventions/partna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/partna-conventions.yml
- group: start
  href: https://artifacts.apis.io/partna/sandbox/partna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/partna-sandbox.yml
- group: design
  href: https://artifacts.apis.io/partna/lifecycle/partna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/partna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/partna/errors/partna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/partna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/partna/conformance/partna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partna-conformance.yml
- group: agent
  href: https://artifacts.apis.io/partna/llms/partna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partna-llms.txt
- group: other
  href: https://artifacts.apis.io/partna/a2a/partna-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/partna-a2a.yml
- group: agent
  href: https://artifacts.apis.io/partna/well-known/partna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partna-well-known.yml
- group: other
  href: https://artifacts.apis.io/partna/hosts/partna-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/partna-hosts.yml
- group: other
  href: https://artifacts.apis.io/partna/vendors/partna-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/partna-vendors.yml
- group: auth
  href: https://artifacts.apis.io/partna/authentication/partna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partna-authentication.yml
- group: auth
  href: https://artifacts.apis.io/partna/security/partna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpartna.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getpartna.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getpartna.com/v4/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getpartna.com/v4/documentation/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.getpartna.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getpartna.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpartna.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.getpartna.com/start
- group: start
  title: ''
  type: Login
  url: https://dashboard.getpartna.com/
- group: operate
  title: ''
  type: Support
  url: https://www.getpartna.com/contact
- group: company
  title: ''
  type: About
  url: https://www.getpartna.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.getpartna.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/getpartna
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getpartna
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getpartna.com/privacy
created: '2026-12-23'
description: Partna is a Y Combinator-backed, stablecoin-powered payment infrastructure company for Africa. Its API lets businesses collect local currencies (NGN, KES, with GHS, MWK and ZMW launching), onramp users from fiat to stablecoins such as USDT and USDC, offramp crypto back to bank or mobile money accounts, and settle cross-border in USD or stablecoins, with KYC, rate locking, payouts, webhooks and hosted onramp/offramp widgets.
image: https://getpartna.com/opengraph-image.jpg
jsonld:
- class_count: 1
  name: Partna Context
  property_count: 2
  slug: partna-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getpartna.com; 3 tools listed.
  name: Partna MCP
  slug: partna-mcp
modified: '2026-12-23'
name: Partna
nav: Providers
network: true
overview: 'Partna publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Admin API, Bank API, and 12 more. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and On-Ramp.


  The Partna catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Partna''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 30 more developer resources.'
plans:
- name: Partna Plans Pricing
  plan_count: 0
  slug: partna-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Partna Rate Limits
  slug: partna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Partna API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: partna-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 58.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Partna Authentication
  slug: partna-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Partna Domain Security
  slug: partna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: partna-collect-and-settle
  slug: partna-collect-and-settle
  url: https://artifacts.apis.io/partna/skills/partna-collect-and-settle.md
- name: partna-offramp
  slug: partna-offramp
  url: https://artifacts.apis.io/partna/skills/partna-offramp.md
- name: partna-onramp
  slug: partna-onramp
  url: https://artifacts.apis.io/partna/skills/partna-onramp.md
- name: partna-staging-test
  slug: partna-staging-test
  url: https://artifacts.apis.io/partna/skills/partna-staging-test.md
slug: partna
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- On-Ramp
- Off-Ramp
- Cross-Border Payments
- Africa
- KYC
- Fintech
website: https://getpartna.com
---
