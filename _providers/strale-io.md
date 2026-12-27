---
access_model:
  confidence: medium
  label: Free trial
  onboarding: unknown
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 1
  name: Strale Agentic Access
  operation_count: 413
  slug: strale-io-agentic-access
  summary_line: 413 operations · 152 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Audit API from Strale, for audit.
  name: Strale Audit API
  slug: strale-io-audit-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: Registration and API key management
  name: Strale Auth API
  slug: strale-io-auth-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Capabilities API from Strale, for capabilities.
  name: Strale Capabilities API
  slug: strale-io-capabilities-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Demand Signals API from Strale, for demand signals.
  name: Strale Demand Signals API
  slug: strale-io-demand-signals-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: Agent discovery endpoints
  name: Strale Discovery API
  slug: strale-io-discovery-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Platform API from Strale, for platform.
  name: Strale Platform API
  slug: strale-io-platform-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Public API from Strale, for public.
  name: Strale Public API
  slug: strale-io-public-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Signup API from Strale, for signup.
  name: Strale Signup API
  slug: strale-io-signup-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Solutions API from Strale, for solutions.
  name: Strale Solutions API
  slug: strale-io-solutions-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: AI-powered capability suggestions
  name: Strale Suggest API
  slug: strale-io-suggest-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Transactions API from Strale, for transactions.
  name: Strale Transactions API
  slug: strale-io-transactions-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: Tool sources, limitations and test history
  name: Strale Trust API
  slug: strale-io-trust-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: Wallet balance and top-ups
  name: Strale Wallet API
  slug: strale-io-wallet-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: The Web3 Assurance API from Strale, for web3 assurance.
  name: Strale Web3 Assurance API
  slug: strale-io-web3-assurance-api
- baseURL: https://api.strale.io
  baseurl_source: declared
  description: Pay-per-call endpoints (USDC on Base, no API key)
  name: Strale X402 API
  slug: strale-io-x402-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/strale-io/agentic-access/strale-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strale-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/strale-io/plans/strale-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strale-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/strale-io/rules/strale-io-rules.yml
  title: ''
  type: Spectral
  url: rules/strale-io-rules.yml
- group: design
  href: https://artifacts.apis.io/strale-io/json-ld/strale-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/strale-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/strale-io/vocabulary/strale-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strale-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/strale-io/data-model/strale-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strale-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/strale-io/conventions/strale-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/strale-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/strale-io/conventions/strale-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strale-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/strale-io/authentication/strale-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strale-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/strale-io/errors/strale-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/strale-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/strale-io/conformance/strale-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strale-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strale-io/llms/strale-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strale-io-llms.txt
- group: other
  href: https://artifacts.apis.io/strale-io/a2a/strale-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/strale-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/strale-io/well-known/strale-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strale-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/strale-io/hosts/strale-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strale-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/strale-io/vendors/strale-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strale-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/strale-io/packages/strale-io-packages.yml
  title: ''
  type: SDKs
  url: packages/strale-io-packages.yml
- group: build
  href: https://artifacts.apis.io/strale-io/packages/strale-io-packages.yml
  title: ''
  type: Packages
  url: packages/strale-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strale.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://strale.io/signup
- group: auth
  title: ''
  type: Security
  url: https://strale.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strale.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://strale.io/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://strale.io/docs
- group: auth
  href: https://artifacts.apis.io/strale-io/security/strale-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strale-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strale.io/
created: '2026-12-24'
description: Strale provides a library of AI agent tools that are billed per call, offering unified access to services such as web search, document reading, data verification, company records, sanctions screening, and adverse‑media checks. Agents can connect via MCP, a REST API, SDKs, or the x402 protocol, simplifying integration and eliminating the need for multiple provider accounts.
image: https://strale.io/og-image.png
json_schemas:
- name: Capability
  property_count: 16
  slug: strale-io-capability
- name: DoAcceptedResponse
  property_count: 2
  slug: strale-io-do-accepted-response
- name: DoRequest
  property_count: 10
  slug: strale-io-do-request
- name: DoResponse
  property_count: 5
  slug: strale-io-do-response
- name: Solution
  property_count: 14
  slug: strale-io-solution
jsonld:
- class_count: 6
  name: Strale Io Context
  property_count: 37
  slug: strale-io-context
layout: provider
modified: '2026-12-24'
name: Strale
nav: Providers
network: true
overview: 'Strale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Audit API, Auth API, Capabilities API, and 12 more. Tagged areas include Company, Artificial Intelligence, Tools, Payments, and Integration.


  The Strale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Strale''s developer surface includes authentication, signup flow, pricing, API reference, and 22 more developer resources.'
plans:
- name: Strale Plans Pricing
  plan_count: 1
  slug: strale-io-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Strale API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: strale-io-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 19.5
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Strale Authentication
  slug: strale-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Strale Domain Security
  slug: strale-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strale-io
tags:
- Company
- Artificial Intelligence
- Tools
- Payments
- Integration
website: https://strale.io/
---
