---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 22
  name: Swop Agentic Access
  operation_count: 110
  slug: swopme-co-agentic-access
  summary_line: 110 operations · 71 acting · 22 human-in-the-loop
api_count: 1
apis:
- description: Swop API provides endpoints for decentralized identity, payments, and AI agent interactions.
  name: Swop API
  slug: swop-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Swop API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Swop API
  slug: swopme-co-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Organization, project, environment, and policy management
  name: Swop Control API
  slug: swopme-co-control-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: OIDC discovery, auth code flow, JWKS, and Sign in with Swop
  name: Swop OIDC API
  slug: swopme-co-oidc-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Managed accounts, linked wallets, and custody flows
  name: Swop Runtime Accounts API
  slug: swopme-co-runtime-accounts-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Email login, external wallet login, session discovery, and MFA
  name: Swop Runtime Auth API
  slug: swopme-co-runtime-auth-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Signing and transaction intents
  name: Swop Runtime Intents API
  slug: swopme-co-runtime-intents-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Delegated session keys for agents and backend workers
  name: Swop Runtime Session Grants API
  slug: swopme-co-runtime-session-grants-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: The runtime-sponsorship API from Swop, for runtime-sponsorship.
  name: Swop Runtime Sponsorship API
  slug: swopme-co-runtime-sponsorship-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: The server-users API from Swop, for server-users.
  name: Swop Server Users API
  slug: swopme-co-server-users-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: The server-wallets API from Swop, for server-wallets.
  name: Swop Server Wallets API
  slug: swopme-co-server-wallets-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: The server-webhooks API from Swop, for server-webhooks.
  name: Swop Server Webhooks API
  slug: swopme-co-server-webhooks-api
- baseURL: https://mcp.swopme.co
  baseurl_source: declared
  description: Health, capabilities, and infrastructure status
  name: Swop System API
  slug: swopme-co-system-api
artifact_total: 36
asyncapis:
- description: ''
  name: Swopme Co Webhooks
  slug: swopme-co-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/swopme-co/rate-limits/swopme-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swopme-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swopme-co/plans/swopme-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swopme-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swopme-co/rules/swopme-co-rules.yml
  title: ''
  type: Spectral
  url: rules/swopme-co-rules.yml
- group: design
  href: https://artifacts.apis.io/swopme-co/json-ld/swopme-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swopme-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/swopme-co/vocabulary/swopme-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swopme-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swopme-co/asyncapi/swopme-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swopme-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swopme-co/data-model/swopme-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swopme-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/swopme-co/changelog/swopme-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swopme-co-changelog.yml
- group: auth
  href: https://artifacts.apis.io/swopme-co/authentication/swopme-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swopme-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/swopme-co/conformance/swopme-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swopme-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swopme-co/llms/swopme-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swopme-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/swopme-co/well-known/swopme-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swopme-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/swopme-co/hosts/swopme-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swopme-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/swopme-co/vendors/swopme-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swopme-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/swopme-co/security/swopme-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swopme-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swopme.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.swopme.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swopme.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.swopme.co/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.swopme.co/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.swop.id
- group: company
  title: ''
  type: Blog
  url: https://www.swopme.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Travisswop
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swopme.co/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swopme.co/privacy.html
coverage:
  checked: '2026-11-26'
  detail: Docs site renders via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.swopme.co/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Swop is a decentralized social and payments platform that lets individuals, businesses, and AI agents own their identity, data, and earnings. Users claim a unique .swop.id, which serves as a personal page, wallet, and login across multiple blockchains. The network supports card and crypto payments, AI‑driven agents, and a token economy, enabling peer‑to‑peer transactions, marketplaces, and subscription services while keeping control in the hands of the user.
image: https://www.swopme.co/assets/og-card.jpg?v=2
json_schemas:
- name: EnvironmentChainRpcConfig
  property_count: 12
  slug: swopme-co-environment-chain-rpc-config
- name: EnvironmentPolicy
  property_count: 13
  slug: swopme-co-environment-policy
- name: GetApiV5IdentityLookupResponse
  property_count: 2
  slug: swopme-co-get-api-v5-identity-lookup-response
- name: GetApiV5MerchantLocationsIdTerminalsResponse
  property_count: 6
  slug: swopme-co-get-api-v5-merchant-locations-id-terminals-response
- name: GetApiV5MerchantLocationsResponse
  property_count: 2
  slug: swopme-co-get-api-v5-merchant-locations-response
- name: GetApiV5MerchantMeResponse
  property_count: 2
  slug: swopme-co-get-api-v5-merchant-me-response
- name: GetLookupResponse
  property_count: 8
  slug: swopme-co-get-lookup-response
- name: HealthResponse
  property_count: 11
  slug: swopme-co-health-response
- name: OidcClientCreateRequest
  property_count: 9
  slug: swopme-co-oidc-client-create-request
- name: OidcDiscoveryDocument
  property_count: 15
  slug: swopme-co-oidc-discovery-document
- name: PostApiV5MerchantEmbedTokenResponse
  property_count: 2
  slug: swopme-co-post-api-v5-merchant-embed-token-response
- name: RuntimeConfigResponse
  property_count: 4
  slug: swopme-co-runtime-config-response
jsonld:
- class_count: 10
  name: Swopme Co Context
  property_count: 18
  slug: swopme-co-context
layout: provider
modified: '2026-11-26'
name: Swop
nav: Providers
network: true
overview: 'Swop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Control API, OIDC API, and 11 more. Tagged areas include Company, Decentralized, Identity, Payments, and Artificial Intelligence.


  The Swop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Swop''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
plans:
- name: Swop Plans Pricing
  plan_count: 1
  slug: swopme-co-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Swop Rate Limits
  slug: swopme-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Swop API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: swopme-co-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 45.2
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 9.1
      derived: 1
      marker_coverage: 8.3
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Swop Authentication
  slug: swopme-co-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Swop Domain Security
  slug: swopme-co-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: swopme-co-create-and-use-server-wallet
  slug: swopme-co-create-and-use-server-wallet
  url: https://artifacts.apis.io/swopme-co/skills/swopme-co-create-and-use-server-wallet.md
- name: swopme-co-create-signing-intent
  slug: swopme-co-create-signing-intent
  url: https://artifacts.apis.io/swopme-co/skills/swopme-co-create-signing-intent.md
- name: swopme-co-replay-webhook-delivery
  slug: swopme-co-replay-webhook-delivery
  url: https://artifacts.apis.io/swopme-co/skills/swopme-co-replay-webhook-delivery.md
slug: swopme-co
tags:
- Company
- Decentralized
- Identity
- Payments
- Artificial Intelligence
website: https://swopme.co/
---
