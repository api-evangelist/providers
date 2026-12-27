---
access_model:
  confidence: medium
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
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 3
  name: Finatic Agentic Access
  operation_count: 68
  slug: finatic-dev-agentic-access
  summary_line: 68 operations · 23 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The account-grants API from Finatic, for account-grants.
  name: Finatic Account Grants API
  slug: finatic-dev-account-grants-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The accounts API from Finatic, for accounts.
  name: Finatic Accounts API
  slug: finatic-dev-accounts-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The integrations API from Finatic, for integrations.
  name: Finatic Integrations API
  slug: finatic-dev-integrations-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: Methods for retrieving market data.
  name: Finatic Market Data API
  slug: finatic-dev-market-data-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The portal API from Finatic, for portal.
  name: Finatic Portal API
  slug: finatic-dev-portal-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The realtime API from Finatic, for realtime.
  name: Finatic Realtime API
  slug: finatic-dev-realtime-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: Methods for managing sessions and authentication.
  name: Finatic Session API
  slug: finatic-dev-session-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The sessions API from Finatic, for sessions.
  name: Finatic Sessions API
  slug: finatic-dev-sessions-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The user-lifecycle API from Finatic, for user-lifecycle.
  name: Finatic User Lifecycle API
  slug: finatic-dev-user-lifecycle-api
- baseURL: https://api.finatic.dev
  baseurl_source: declared
  description: The webhooks API from Finatic, for webhooks.
  name: Finatic Webhooks API
  slug: finatic-dev-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Finatic Dev Webhooks
  slug: finatic-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/finatic-dev/agentic-access/finatic-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finatic-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finatic-dev/plans/finatic-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finatic-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/rules/finatic-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/finatic-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/json-ld/finatic-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finatic-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/finatic-dev/vocabulary/finatic-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finatic-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finatic-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/asyncapi/finatic-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finatic-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/data-model/finatic-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finatic-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/finatic-dev/changelog/finatic-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finatic-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/conventions/finatic-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finatic-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/conventions/finatic-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finatic-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finatic-dev/authentication/finatic-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finatic-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/errors/finatic-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finatic-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finatic-dev/conformance/finatic-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finatic-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finatic-dev/llms/finatic-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finatic-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/finatic-dev/mcp/finatic-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finatic-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finatic-dev/well-known/finatic-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finatic-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/finatic-dev/hosts/finatic-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finatic-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/finatic-dev/vendors/finatic-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finatic-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/finatic-dev/packages/finatic-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/finatic-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/finatic-dev/packages/finatic-dev-packages.yml
  title: ''
  type: Packages
  url: packages/finatic-dev-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finatic.dev\
- group: auth
  href: https://artifacts.apis.io/finatic-dev/security/finatic-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finatic-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finatic.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://finatic.dev/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://finatic.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://finatic.dev/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://finatic.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://finatic.dev/docs/quick-start/quick-start
- group: start
  title: ''
  type: Login
  url: https://finatic.dev/auth/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://finatic.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finatic.dev/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://finatic.dev/security
- group: start
  title: ''
  type: SignUp
  url: https://finatic.dev/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finatic.dev/terms-of-service
created: '2026-12-24'
description: Finatic provides a Brokerage API that enables fintech product teams to integrate brokerage services into their applications. The platform connects to over 550 brokers and exchanges, offering sandbox access, free tier, and dedicated support for scaling. It supports account data retrieval, position management, and trade execution across multiple broker integrations, with SDKs and comprehensive documentation for developers.
image: https://finatic.dev/images/social/finatic-social-card.png
json_schemas:
- name: FDXWebhookRedeliveryCreate
  property_count: 6
  slug: finatic-dev-fdxwebhook-redelivery-create
- name: FDXWebhookSubscriptionCreate
  property_count: 4
  slug: finatic-dev-fdxwebhook-subscription-create
- name: FinaticResponse_FDXV1Account_
  property_count: 4
  slug: finatic-dev-finatic-response-fdxv1-account
- name: FinaticResponse_list_FDXV1Account__
  property_count: 4
  slug: finatic-dev-finatic-response-list-fdxv1-account
- name: FinaticResponse_list_FDXV1Balance__
  property_count: 4
  slug: finatic-dev-finatic-response-list-fdxv1-balance
- name: FinaticResponse_list_FDXV1Transaction__
  property_count: 4
  slug: finatic-dev-finatic-response-list-fdxv1-transaction
jsonld:
- class_count: 120
  name: Finatic Dev Context
  property_count: 454
  slug: finatic-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.finatic.dev.
  name: Finatic MCP Server
  slug: finatic-dev-mcp-yml
modified: '2026-12-24'
name: Finatic
nav: Providers
network: true
overview: 'Finatic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account Grants API, Accounts API, Integrations API, and 7 more. Tagged areas include Company, Brokerage, Fintech, and Trading.


  The Finatic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Finatic''s developer surface includes changelog, authentication, API reference, engineering blog, documentation, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Finatic Plans Pricing
  plan_count: 2
  slug: finatic-dev-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Finatic API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 14
  slug: finatic-dev-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.6
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 59.9
    discoverability: 66.7
    operational_transparency: 31.0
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
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Finatic Authentication
  slug: finatic-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Finatic Domain Security
  slug: finatic-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: finatic-dev-create-and-retrieve-session
  slug: finatic-dev-create-and-retrieve-session
  url: https://artifacts.apis.io/finatic-dev/skills/finatic-dev-create-and-retrieve-session.md
- name: finatic-dev-create-manage-order
  slug: finatic-dev-create-manage-order
  url: https://artifacts.apis.io/finatic-dev/skills/finatic-dev-create-manage-order.md
- name: finatic-dev-create-webhook-subscription
  slug: finatic-dev-create-webhook-subscription
  url: https://artifacts.apis.io/finatic-dev/skills/finatic-dev-create-webhook-subscription.md
- name: finatic-dev-offboard-user-and-broker
  slug: finatic-dev-offboard-user-and-broker
  url: https://artifacts.apis.io/finatic-dev/skills/finatic-dev-offboard-user-and-broker.md
- name: finatic-dev-revoke-account-grant
  slug: finatic-dev-revoke-account-grant
  url: https://artifacts.apis.io/finatic-dev/skills/finatic-dev-revoke-account-grant.md
slug: finatic-dev
tags:
- Company
- Brokerage
- Fintech
- Trading
website: https://finatic.dev/
---
