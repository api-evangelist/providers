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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Accounts API from Tesser — 5 operation(s) for accounts.
  name: Tesser Accounts API
  slug: tesser-accounts-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Admin API from Tesser — 1 operation(s) for admin.
  name: Tesser Admin API
  slug: tesser-admin-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The API Keys API from Tesser — 3 operation(s) for api keys.
  name: Tesser API Keys API
  slug: tesser-api-keys-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Counterparties API from Tesser — 2 operation(s) for counterparties.
  name: Tesser Counterparties API
  slug: tesser-counterparties-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Currencies API from Tesser — 1 operation(s) for currencies.
  name: Tesser Currencies API
  slug: tesser-currencies-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The health API from Tesser — 2 operation(s) for health.
  name: Tesser Health API
  slug: tesser-health-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The MCP API from Tesser — 1 operation(s) for mcp.
  name: Tesser MCP API
  slug: tesser-mcp-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Networks API from Tesser — 1 operation(s) for networks.
  name: Tesser Networks API
  slug: tesser-networks-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Organizations API from Tesser — 2 operation(s) for organizations.
  name: Tesser Organizations API
  slug: tesser-organizations-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Payments API from Tesser — 7 operation(s) for payments.
  name: Tesser Payments API
  slug: tesser-payments-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Tenants API from Tesser — 2 operation(s) for tenants.
  name: Tesser Tenants API
  slug: tesser-tenants-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Treasury API from Tesser — 12 operation(s) for treasury.
  name: Tesser Treasury API
  slug: tesser-treasury-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The Users API from Tesser — 2 operation(s) for users.
  name: Tesser Users API
  slug: tesser-users-api
- baseURL: https://api.tesser.xyz
  baseurl_source: declared
  description: The webhooks API from Tesser — 6 operation(s) for webhooks.
  name: Tesser Webhooks API
  slug: tesser-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Tesser Webhooks
  slug: tesser-webhooks
collections:
- collection_type: open
  name: Tesser Accounts API
  slug: open-tesser-accounts-api
- collection_type: open
  name: Tesser Accounts Admin API
  slug: open-tesser-admin-api
- collection_type: open
  name: Tesser Accounts API Keys API
  slug: open-tesser-api-keys-api
- collection_type: open
  name: Tesser Accounts Counterparties API
  slug: open-tesser-counterparties-api
- collection_type: open
  name: Tesser Accounts Currencies API
  slug: open-tesser-currencies-api
- collection_type: open
  name: Tesser Accounts health API
  slug: open-tesser-health-api
- collection_type: open
  name: Tesser Accounts MCP API
  slug: open-tesser-mcp-api
- collection_type: open
  name: Tesser Accounts Networks API
  slug: open-tesser-networks-api
- collection_type: open
  name: Tesser Accounts Organizations API
  slug: open-tesser-organizations-api
- collection_type: open
  name: Tesser Accounts Payments API
  slug: open-tesser-payments-api
- collection_type: open
  name: Tesser Accounts Tenants API
  slug: open-tesser-tenants-api
- collection_type: open
  name: Tesser Accounts Treasury API
  slug: open-tesser-treasury-api
- collection_type: open
  name: Tesser Accounts Users API
  slug: open-tesser-users-api
- collection_type: open
  name: Tesser Accounts webhooks API
  slug: open-tesser-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/tesser/capabilities/tesser-capability-edges.yml
  title: Tesser Business Capability Map
  type: CapabilityMap
  url: capabilities/tesser-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/tesser/security/tesser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesser-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tesser.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tesser.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tesser.xyz/api/v1/schema.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tesser.xyz/overviews/authentication
- group: company
  title: ''
  type: Website
  url: https://tesser.xyz
- group: start
  title: ''
  type: SignUp
  url: https://app.tesser.xyz
- group: start
  title: ''
  type: Login
  url: https://app.tesser.xyz
- group: operate
  title: ''
  type: Support
  url: https://tesser.xyz/#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tesser.xyz/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tesser.xyz/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tesser-payments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tesserpayments/
- group: docs
  href: https://artifacts.apis.io/tesser/openapi/_original/tesser-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/tesser-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/tesser/llms/tesser-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesser-llms.txt
- group: auth
  href: https://artifacts.apis.io/tesser/authentication/tesser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tesser-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tesser/mcp/tesser-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tesser-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tesser/well-known/tesser-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesser-well-known.yml
- group: build
  href: https://artifacts.apis.io/tesser/packages/tesser-packages.yml
  title: ''
  type: Packages
  url: packages/tesser-packages.yml
- group: build
  href: https://artifacts.apis.io/tesser/packages/tesser-packages.yml
  title: ''
  type: SDKs
  url: packages/tesser-packages.yml
- group: agent
  href: https://artifacts.apis.io/tesser/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tesser/conventions/tesser-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tesser-conventions.yml
- group: design
  href: https://artifacts.apis.io/tesser/errors/tesser-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tesser-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tesser/asyncapi/tesser-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tesser-webhooks.yml
- group: start
  href: https://artifacts.apis.io/tesser/sandbox/tesser-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tesser-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tesser/lifecycle/tesser-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tesser-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tesser/conformance/tesser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesser-conformance.yml
- group: design
  href: https://artifacts.apis.io/tesser/data-model/tesser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tesser-data-model.yml
- group: other
  href: https://artifacts.apis.io/tesser/overlays/tesser-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tesser-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/tesser/terms/tesser-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tesser-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tesser/privacy/tesser-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tesser-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tesser/eligibility/tesser-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tesser-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tesser/data-license/tesser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tesser-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tesser-payments/skills
created: '2026-07-17'
description: Tesser is a New York-based stablecoin payments infrastructure company that lets licensed financial institutions, banks, fintechs, and payment service providers move money across borders instantly and compliantly on modern stablecoin rails. Its full-stack platform handles wallet provisioning, treasury management, compliance orchestration, and reconciliation, letting institutions integrate stablecoin payments in under a month. The Tesser API (OpenAPI 3.1, v1) exposes accounts, counterparties, tenants, payments, and treasury operations (deposits, withdrawals, rebalances) secured with Auth0 client-credentials JWTs, plus Ed25519-signed webhooks, first-party TypeScript and Kotlin signer SDKs, a published Model Context Protocol server, and an open-source agentic onboarding skill. Founded by Geetha Panchapakesan (ex-MoneyGram, Visa Direct, Circle); raised a $4.5M seed in October 2025 led by Castle Island Ventures with Anthemis, Strobe Ventures, and Digital Currency Group.
image: https://raw.githubusercontent.com/tesser-payments/public/8ec11667adbdf3ba7ea626044483a24ba1a504f1/tesser-logo-Blue.svg
layout: provider
mcp_servers:
- description: The Tesser MCP server exposes every public Tesser API endpoint as a tool that AI agents can discover and invoke over Streamable HTTP. It is also modeled in the OpenAPI as the POST /v1/mcp operation (o
  name: Tesser MCP Server
  slug: tesser-payments
modified: '2026-07-21'
name: Tesser
nav: Providers
network: true
overview: 'Tesser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Admin API, API Keys API, and 11 more. Tagged areas include Company, Payments, Stablecoins, Cross-Border Payments, and Fintech.


  The Tesser catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tesser''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, sandbox, and 28 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Tesser API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 11
  slug: tesser-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.43
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tesser/tesser-2026-08-17T082322.png
security:
- kind: authentication
  name: Tesser Authentication
  slug: tesser-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: Tesser Domain Security
  slug: tesser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tesser-deposit-via-liquidity-provider
  slug: tesser-deposit-via-liquidity-provider
  url: https://artifacts.apis.io/tesser/skills/tesser-deposit-via-liquidity-provider.md
- name: tesser-send-stablecoin-payout
  slug: tesser-send-stablecoin-payout
  url: https://artifacts.apis.io/tesser/skills/tesser-send-stablecoin-payout.md
- name: setup-openfx
  slug: tesser-setup-openfx
  url: https://artifacts.apis.io/tesser/skills/tesser-setup-openfx.md
slug: tesser
tags:
- Company
- Payments
- Stablecoins
- Cross-Border Payments
- Fintech
- Treasury
- Banking
- Blockchain
- Compliance
- MCP
- Developer Platform
website: https://tesser.xyz
---
