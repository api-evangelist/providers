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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 6
  name: Nevermined Agentic Access
  operation_count: 102
  slug: nevermined-app-agentic-access
  summary_line: 102 operations · 49 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Agent Services Catalog API from Nevermined — 17 operation(s) for agent services catalog.
  name: Nevermined Agent Services Catalog API
  slug: nevermined-app-agent-services-catalog-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The ARD Registry API from Nevermined — 3 operation(s) for ard registry.
  name: Nevermined ARD Registry API
  slug: nevermined-app-ard-registry-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Delegation API from Nevermined — 4 operation(s) for delegation.
  name: Nevermined Delegation API
  slug: nevermined-app-delegation-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Info API from Nevermined — 2 operation(s) for info.
  name: Nevermined Info API
  slug: nevermined-app-info-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The OAuth API from Nevermined — 3 operation(s) for oauth.
  name: Nevermined OAuth API
  slug: nevermined-app-oauth-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Organizations - Integration API from Nevermined — 3 operation(s) for organizations - integration.
  name: Nevermined Organizations - Integration API
  slug: nevermined-app-organizations-integration-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Payment Methods API from Nevermined — 2 operation(s) for payment methods.
  name: Nevermined Payment Methods API
  slug: nevermined-app-payment-methods-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Protocol API from Nevermined — 18 operation(s) for protocol.
  name: Nevermined Protocol API
  slug: nevermined-app-protocol-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Router API from Nevermined — 18 operation(s) for router.
  name: Nevermined Router API
  slug: nevermined-app-router-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Subscription - Agent API from Nevermined — 7 operation(s) for subscription - agent.
  name: Nevermined Subscription - Agent API
  slug: nevermined-app-subscription-agent-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Subscription API from Nevermined — 7 operation(s) for subscription.
  name: Nevermined Subscription API
  slug: nevermined-app-subscription-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The Well-Known API from Nevermined — 8 operation(s) for well-known.
  name: Nevermined Well Known API
  slug: nevermined-app-well-known-api
- baseURL: https://api.live.nevermined.app
  baseurl_source: declared
  description: The X402 API from Nevermined — 4 operation(s) for x402.
  name: Nevermined X402 API
  slug: nevermined-app-x402-api
artifact_total: 31
asyncapis:
- description: ''
  name: Nevermined App Webhooks
  slug: nevermined-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nevermined-app/capabilities/nevermined-app-capability-edges.yml
  title: Nevermined Business Capability Map
  type: CapabilityMap
  url: capabilities/nevermined-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nevermined-app/agentic-access/nevermined-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nevermined-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nevermined-app/plans/nevermined-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nevermined-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/rules/nevermined-app-rules.yml
  title: ''
  type: Spectral
  url: rules/nevermined-app-rules.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/json-ld/nevermined-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nevermined-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/nevermined-app/vocabulary/nevermined-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nevermined-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nevermined-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/asyncapi/nevermined-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nevermined-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/data-model/nevermined-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nevermined-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/nevermined-app/cli/nevermined-app-cli.yml
  title: ''
  type: CLI
  url: cli/nevermined-app-cli.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/conventions/nevermined-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nevermined-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/conventions/nevermined-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nevermined-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://nevermined.app/legal/data-privacy
- group: auth
  href: https://artifacts.apis.io/nevermined-app/authentication/nevermined-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevermined-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/lifecycle/nevermined-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nevermined-app-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/nevermined-app/errors/nevermined-app-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/nevermined-app-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/errors/nevermined-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevermined-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nevermined-app/conformance/nevermined-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevermined-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nevermined-app/llms/nevermined-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevermined-app-llms.txt
- group: other
  href: https://artifacts.apis.io/nevermined-app/a2a/nevermined-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nevermined-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-app/well-known/nevermined-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevermined-app-security.txt
- group: auth
  href: https://artifacts.apis.io/nevermined-app/well-known/nevermined-app-nevermined-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevermined-app-nevermined-security.txt
- group: agent
  href: https://artifacts.apis.io/nevermined-app/well-known/nevermined-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevermined-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevermined-app/hosts/nevermined-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevermined-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nevermined-app/vendors/nevermined-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nevermined-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nevermined.app/legal/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://nevermined.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nevermined-io
- group: start
  title: ''
  type: GettingStarted
  url: https://nevermined.ai/docs/integrate/quickstart/typescript
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nevermined.app/
- group: docs
  title: ''
  type: APIReference
  url: https://nevermined.ai/docs/llms.txt
- group: auth
  href: https://artifacts.apis.io/nevermined-app/security/nevermined-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nevermined-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nevermined-app/security/nevermined-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevermined-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevermined.app/
created: '2026-11-20'
description: Nevermined is the agentic payments platform that enables registration of AI agents, design of usage‑based plans, and acceptance of payments in fiat and crypto via HTTP‑native (x402), MCP, or A2A access. It provides tools for developers to integrate AI‑driven services with flexible billing and supports both traditional and blockchain‑based transactions, aiming to simplify monetization of AI capabilities for enterprises and developers alike.
image: https://nevermined.app/og-image.png
json_schemas:
- name: CommerceRouteRequestDto
  property_count: 16
  slug: nevermined-app-commerce-route-request-dto
- name: DelegationDetailsDto
  property_count: 24
  slug: nevermined-app-delegation-details-dto
- name: OwnerCatalogListingDto
  property_count: 85
  slug: nevermined-app-owner-catalog-listing-dto
- name: ProxyRequestDto
  property_count: 16
  slug: nevermined-app-proxy-request-dto
- name: QuoteResultDto
  property_count: 15
  slug: nevermined-app-quote-result-dto
- name: RouterPaymentRecordDto
  property_count: 34
  slug: nevermined-app-router-payment-record-dto
jsonld:
- class_count: 120
  name: Nevermined App Context
  property_count: 468
  slug: nevermined-app-context
layout: provider
modified: '2026-11-20'
name: Nevermined
nav: Providers
network: true
overview: 'Nevermined publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Services Catalog API, ARD Registry API, Delegation API, and 10 more. Tagged areas include Payments, Artificial Intelligence, Platform, Fintech, and AI Agents.


  The Nevermined catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nevermined''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, and 29 more developer resources.'
plans:
- name: Nevermined Plans Pricing
  plan_count: 5
  slug: nevermined-app-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Nevermined API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 9
  slug: nevermined-app-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 19.5
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nevermined Authentication
  slug: nevermined-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Nevermined Domain Security
  slug: nevermined-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nevermined Vulnerability Disclosure
  slug: nevermined-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: nevermined-app-manage-delegations
  slug: nevermined-app-manage-delegations
  url: https://artifacts.apis.io/nevermined-app/skills/nevermined-app-manage-delegations.md
- name: nevermined-app-pay-router-request
  slug: nevermined-app-pay-router-request
  url: https://artifacts.apis.io/nevermined-app/skills/nevermined-app-pay-router-request.md
- name: nevermined-app-publish-listing
  slug: nevermined-app-publish-listing
  url: https://artifacts.apis.io/nevermined-app/skills/nevermined-app-publish-listing.md
- name: nevermined-app-subscription-call
  slug: nevermined-app-subscription-call
  url: https://artifacts.apis.io/nevermined-app/skills/nevermined-app-subscription-call.md
slug: nevermined-app
tags:
- Payments
- Artificial Intelligence
- Platform
- Fintech
- AI Agents
website: https://nevermined.app/
---
