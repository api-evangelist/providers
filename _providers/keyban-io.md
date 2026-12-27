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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 12
  name: Keyban Agentic Access
  operation_count: 384
  slug: keyban-io-agentic-access
  summary_line: 384 operations · 208 acting · 12 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Manage customer accounts
  name: Keyban Accounts API
  slug: keyban-io-accounts-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Agent Wallet Missions API from Keyban, for agent wallet missions.
  name: Keyban Agent Wallet Missions API
  slug: keyban-io-agent-wallet-missions-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Agent Wallet Signers API from Keyban, for agent wallet signers.
  name: Keyban Agent Wallet Signers API
  slug: keyban-io-agent-wallet-signers-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Manage blockchain wallets for agents
  name: Keyban Agent Wallets API
  slug: keyban-io-agent-wallets-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Manage applications
  name: Keyban Applications API
  slug: keyban-io-applications-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Subscription plans, Chargebee customers, and billing portal
  name: Keyban Billing API
  slug: keyban-io-billing-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Destination Rules API from Keyban, for destination rules.
  name: Keyban Destination Rules API
  slug: keyban-io-destination-rules-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Digital Product Passport - passports and product sheets
  name: Keyban DPP API
  slug: keyban-io-dpp-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Events API from Keyban, for events.
  name: Keyban Events API
  slug: keyban-io-events-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Exchange Rate API from Keyban, for exchange rate.
  name: Keyban Exchange Rate API
  slug: keyban-io-exchange-rate-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Bulk data import jobs and progress tracking
  name: Keyban Import API
  slug: keyban-io-import-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Third-party integrations (Shopify, Zelty)
  name: Keyban Integrations API
  slug: keyban-io-integrations-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Legal API from Keyban, for legal.
  name: Keyban Legal API
  slug: keyban-io-legal-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: LLM chat completions
  name: Keyban LLM API
  slug: keyban-io-llm-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Loyalty program - accounts, reward tiers, points of sale
  name: Keyban Loyalty API
  slug: keyban-io-loyalty-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Business metrics for Loyalty, DPP, and platform
  name: Keyban Metrics API
  slug: keyban-io-metrics-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Multisig Wallets API from Keyban, for multisig wallets.
  name: Keyban Multisig Wallets API
  slug: keyban-io-multisig-wallets-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Read and update the active organization
  name: Keyban Organizations API
  slug: keyban-io-organizations-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Push API from Keyban, for push.
  name: Keyban Push API
  slug: keyban-io-push-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: Organization usage quotas and limits
  name: Keyban Quotas API
  slug: keyban-io-quotas-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Shared Budgets API from Keyban, for shared budgets.
  name: Keyban Shared Budgets API
  slug: keyban-io-shared-budgets-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Trust API from Keyban, for trust.
  name: Keyban Trust API
  slug: keyban-io-trust-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Wallet Policy API from Keyban, for wallet policy.
  name: Keyban Wallet Policy API
  slug: keyban-io-wallet-policy-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The Webhook API from Keyban, for webhook.
  name: Keyban Webhook API
  slug: keyban-io-webhook-api
- baseURL: https://api.prod.keyban.io
  baseurl_source: declared
  description: The x402 Discovery API from Keyban, for x402 discovery.
  name: Keyban x402 Discovery API
  slug: keyban-io-x402-discovery-api
artifact_total: 51
common:
- group: agent
  href: https://artifacts.apis.io/keyban-io/agentic-access/keyban-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keyban-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/keyban-io/plans/keyban-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keyban-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/rules/keyban-io-rules.yml
  title: ''
  type: Spectral
  url: rules/keyban-io-rules.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/json-ld/keyban-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keyban-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/keyban-io/vocabulary/keyban-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keyban-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keyban-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/data-model/keyban-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keyban-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/keyban-io/cli/keyban-io-cli.yml
  title: ''
  type: CLI
  url: cli/keyban-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/keyban-io/changelog/keyban-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keyban-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/conventions/keyban-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/keyban-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/conventions/keyban-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keyban-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/keyban-io/sandbox/keyban-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/keyban-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/keyban-io/security/keyban-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/keyban-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keyban-io/authentication/keyban-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keyban-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/keyban-io/lifecycle/keyban-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/keyban-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/lifecycle/keyban-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keyban-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/keyban-io/errors/keyban-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/keyban-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/errors/keyban-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keyban-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keyban-io/conformance/keyban-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyban-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/keyban-io/overlays/keyban-io-agent-wallet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keyban-io-agent-wallet-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/keyban-io/llms/keyban-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyban-io-llms.txt
- group: build
  href: https://artifacts.apis.io/keyban-io/mcp/keyban-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/keyban-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/keyban-io/mcp/keyban-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keyban-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/keyban-io/well-known/keyban-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keyban-io-security.txt
- group: auth
  href: https://artifacts.apis.io/keyban-io/well-known/keyban-io-keyban-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keyban-io-keyban-security.txt
- group: agent
  href: https://artifacts.apis.io/keyban-io/well-known/keyban-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keyban-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/keyban-io/hosts/keyban-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/keyban-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/keyban-io/integrations/keyban-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/keyban-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/keyban-io/vendors/keyban-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/keyban-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/keyban-io/packages/keyban-io-packages.yml
  title: ''
  type: SDKs
  url: packages/keyban-io-packages.yml
- group: build
  href: https://artifacts.apis.io/keyban-io/packages/keyban-io-packages.yml
  title: ''
  type: Packages
  url: packages/keyban-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.keyban.io/trust/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.prod.keyban.io`\n-
- group: auth
  href: https://artifacts.apis.io/keyban-io/security/keyban-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keyban-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keyban-io/security/keyban-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyban-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyban.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keyban.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.keyban.io/backend-openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keyban.io/solutions/agent-wallet/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keyban.io/en/pricing/agent-wallet/
- group: company
  title: ''
  type: Blog
  url: https://www.keyban.io/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.keyban.io/en/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keyban.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.keyban.io/overview/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keyban-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.keyban.io/overview/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keyban.io/en/privacy-policy/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.keyban.io/en/legal-notice/
- group: start
  title: ''
  type: Login
  url: https://admin.keyban.io/
- group: start
  title: ''
  type: SignUp
  url: https://admin.keyban.io/signup?plan=agent-wallet-free-plan-eur-monthly&lang=en
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/HynWPbX36j
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keyban-io
created: '2026-12-24'
description: Keyban (Keyban SAS, Paris, France) builds agentic-commerce infrastructure. Its flagship Agent Wallet gives each AI agent its own non-custodial wallet, connected through the Keyban MCP server, CLI or API, that pays online services per call over the x402 machine-to-machine payment protocol (USDC) while Keyban's servers enforce spending policies, budgets, missions and human approvals before co-signing. Keyban also offers Trust (verifiable, brand-signed product data for AI agents) and Digital Passport (active digital product passports), with an admin dashboard and a backend REST API.
image: https://www.keyban.io/keyban-logo.jpg
json_schemas:
- name: ApplicationDto_Output
  property_count: 16
  slug: keyban-io-application-dto-output
- name: CreateDppPassportDto
  property_count: 13
  slug: keyban-io-create-dpp-passport-dto
- name: DppPassportDto
  property_count: 34
  slug: keyban-io-dpp-passport-dto
- name: EventListDto
  property_count: 2
  slug: keyban-io-event-list-dto
- name: MissionDetailDto_Output
  property_count: 17
  slug: keyban-io-mission-detail-dto-output
- name: MissionDto_Output
  property_count: 12
  slug: keyban-io-mission-dto-output
- name: PaginatedApplicationDto_Output
  property_count: 2
  slug: keyban-io-paginated-application-dto-output
- name: PaginatedDppPassportDto
  property_count: 2
  slug: keyban-io-paginated-dpp-passport-dto
- name: PaginatedMissionDto_Output
  property_count: 2
  slug: keyban-io-paginated-mission-dto-output
- name: UpdateDppPassportDto
  property_count: 12
  slug: keyban-io-update-dpp-passport-dto
jsonld:
- class_count: 120
  name: Keyban Io Context
  property_count: 311
  slug: keyban-io-context
layout: provider
mcp_servers:
- description: Keyban ships its MCP server inside the Keyban CLI (npm @keyban/cli). `keyban mcp` runs it next to the agent over stdio and serves the wallet tools (pay x402 services, balance, spending, missions); whe
  name: Keyban MCP server (@keyban/cli mcp)
  slug: keyban-mcp-server-keyban-cli-mcp
modified: '2026-12-24'
name: Keyban
nav: Providers
network: true
overview: 'Keyban publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, Agent Wallet Missions API, Agent Wallet Signers API, and 22 more. Tagged areas include Company, AI Agents, Agentic Commerce, Payments, and Wallets.


  The Keyban catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keyban''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Keyban Plans Pricing
  plan_count: 5
  slug: keyban-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Keyban Rate Limits
  slug: keyban-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Keyban API Rules
  rule_count: 62
  severity_counts:
    error: 44
    hint: 0
    info: 6
    warn: 12
  slug: keyban-io-rules
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 86.0
    discoverability: 81.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Keyban Authentication
  slug: keyban-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keyban Domain Security
  slug: keyban-io-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keyban Vulnerability Disclosure
  slug: keyban-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: keyban-io-manage-webhooks
  slug: keyban-io-manage-webhooks
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-manage-webhooks.md
- name: keyban-agent-wallet-integrate
  slug: keyban-io-provider-keyban-agent-wallet-integrate
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-provider-keyban-agent-wallet-integrate.md
- name: keyban-agent-wallet-setup
  slug: keyban-io-provider-keyban-agent-wallet-setup
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-provider-keyban-agent-wallet-setup.md
- name: keyban-agent-wallet
  slug: keyban-io-provider-keyban-agent-wallet
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-provider-keyban-agent-wallet.md
- name: keyban-io-review-and-approve-spending
  slug: keyban-io-review-and-approve-spending
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-review-and-approve-spending.md
- name: keyban-io-run-a-mission
  slug: keyban-io-run-a-mission
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-run-a-mission.md
- name: keyban-io-set-up-agent-wallet-with-policy
  slug: keyban-io-set-up-agent-wallet-with-policy
  url: https://artifacts.apis.io/keyban-io/skills/keyban-io-set-up-agent-wallet-with-policy.md
slug: keyban-io
tags:
- Company
- AI Agents
- Agentic Commerce
- Payments
- Wallets
- x402
- MCP
- Blockchain
- Digital Product Passport
- Stablecoins
website: https://keyban.io/
---
