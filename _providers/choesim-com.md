---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: ChoEsim Agentic Access
  operation_count: 19
  slug: choesim-com-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Partner account identity, returning the partner account and API key context behind the calling key.
  name: ChoEsim Account API
  slug: choesim-com-account-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Wholesale catalogue of travel eSIM plans with partner pricing, plan detail, and price quotes before ordering.
  name: ChoEsim Catalogue API
  slug: choesim-com-catalogue-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Look up an issued eSIM, its activation details and its data usage.
  name: ChoEsim E SIMs API
  slug: choesim-com-esims-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Event log, event resend, and webhook endpoint management including signing-secret rotation.
  name: ChoEsim Events and webhooks API
  slug: choesim-com-events-and-webhooks-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Place, list, read and cancel wholesale eSIM orders paid from the partner wallet.
  name: ChoEsim Orders API
  slug: choesim-com-orders-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Sandbox-only wallet top-up for testing with cesim_test_ keys.
  name: ChoEsim Sandbox API
  slug: choesim-com-sandbox-api
- baseURL: https://choesim.com/partner/v1
  baseurl_source: declared
  description: Partner prepaid wallet balance and ledger entries.
  name: ChoEsim Wallet API
  slug: choesim-com-wallet-api
- description: 'Read-only, no-sign-in remote MCP server for the ChoEsim retail storefront. Tools search plans, fetch a plan, read policies and list destinations and regions, and plan results carry a choesim.com cart '
  name: ChoEsim MCP Server
  slug: choesim-com-mcp-server
artifact_total: 27
asyncapis:
- description: ''
  name: Choesim Com Webhooks
  slug: choesim-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/choesim-com/capabilities/choesim-com-capability-edges.yml
  title: ChoEsim Business Capability Map
  type: CapabilityMap
  url: capabilities/choesim-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/choesim-com/agentic-access/choesim-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/choesim-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/rules/choesim-com-rules.yml
  title: ''
  type: Spectral
  url: rules/choesim-com-rules.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/json-ld/choesim-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/choesim-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/choesim-com/vocabulary/choesim-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/choesim-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/choesim-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/asyncapi/choesim-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/choesim-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/data-model/choesim-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/choesim-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/errors/choesim-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/choesim-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/conformance/choesim-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/choesim-com-conformance.yml
- group: start
  title: ''
  type: Login
  url: https://choesim.com/login/
- group: commercial
  href: https://artifacts.apis.io/choesim-com/plans/choesim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/choesim-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/choesim-com/changelog/choesim-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/choesim-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/conventions/choesim-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/choesim-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/conventions/choesim-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/choesim-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/choesim-com/authentication/choesim-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/choesim-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/choesim-com/lifecycle/choesim-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/choesim-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/choesim-com/lifecycle/choesim-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/choesim-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/choesim-com/llms/choesim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choesim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/choesim-com/hosts/choesim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/choesim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/choesim-com/vendors/choesim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/choesim-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://choesim.com/partners/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/choesim-com/security/choesim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choesim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://choesim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://choesim.com/partners/docs/api-guide/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://choesim.com/partners/
- group: docs
  title: ''
  type: APIReference
  url: https://choesim.com/partners/docs/api-guide/
- group: start
  title: ''
  type: GettingStarted
  url: https://choesim.com/guide/
- group: operate
  title: ''
  type: Support
  url: https://choesim.com/help/
- group: company
  title: ''
  type: Blog
  url: https://choesim.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choesim.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choesim.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://choesim.com/partners/
- group: operate
  title: ''
  type: Contact
  url: https://choesim.com/contact/
- group: docs
  title: ''
  type: OpenAPI
  url: https://choesim.com/partners/openapi.yaml
- group: other
  title: ''
  type: Affiliate
  url: https://choesim.com/affiliate/
created: '2026-12-02'
description: ChoEsim offers a partner API that enables resellers to integrate travel eSIM data plans into their services. The API provides endpoints for retrieving available plans, creating quotes, managing orders, handling wallets, and processing webhooks. It uses a base URL of https://choesim.com/partner/v1 and requires Bearer token authentication with scoped API keys. The service supports both live and sandbox environments, delivering JSON responses and detailed error handling for robust integration.
image: https://choesim.com/og-image.png
json_schemas:
- name: Esim
  property_count: 6
  slug: choesim-com-esim
- name: EsimUsage
  property_count: 9
  slug: choesim-com-esim-usage
- name: Me
  property_count: 5
  slug: choesim-com-me
- name: OrderCreate
  property_count: 4
  slug: choesim-com-order-create
- name: Order
  property_count: 14
  slug: choesim-com-order
- name: Plan
  property_count: 10
  slug: choesim-com-plan
- name: Quote
  property_count: 5
  slug: choesim-com-quote
- name: WalletEntryList
  property_count: 4
  slug: choesim-com-wallet-entry-list
- name: Wallet
  property_count: 6
  slug: choesim-com-wallet
- name: WebhookEndpoint
  property_count: 9
  slug: choesim-com-webhook-endpoint
jsonld:
- class_count: 24
  name: Choesim Com Context
  property_count: 69
  slug: choesim-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at choesim.com; 5 tools listed.
  name: ChoEsim MCP server
  slug: choesim
modified: '2026-12-06'
name: ChoEsim
nav: Providers
network: true
overview: 'ChoEsim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Catalogue API, E SIMs API, and 5 more. Tagged areas include eSIM, Travel, Wholesale, and Partners.


  The ChoEsim catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ChoEsim''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: ChoEsim Plans Pricing
  plan_count: 34
  slug: choesim-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ChoEsim API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: choesim-com-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.14
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/choesim-com/choesim-com-2026-12-08T195951.png
security:
- kind: authentication
  name: ChoEsim Authentication
  slug: choesim-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ChoEsim Domain Security
  slug: choesim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: choesim-com-partner-api
  slug: choesim-com-partner-api
  url: https://artifacts.apis.io/choesim-com/skills/choesim-com-partner-api.md
slug: choesim-com
tags:
- eSIM
- Travel
- Wholesale
- Partners
website: https://choesim.com/
---
