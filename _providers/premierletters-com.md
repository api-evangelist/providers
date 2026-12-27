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
    event_surface_described: documented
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Premier Letters Agentic Access
  operation_count: 23
  slug: premierletters-com-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Agent API from Premier Letters — 2 operation(s) for agent.
  name: Premier Letters Agent API
  slug: premierletters-com-agent-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Auth API from Premier Letters — 1 operation(s) for auth.
  name: Premier Letters Auth API
  slug: premierletters-com-auth-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Balance API from Premier Letters — 2 operation(s) for balance.
  name: Premier Letters Balance API
  slug: premierletters-com-balance-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Catalog API from Premier Letters — 1 operation(s) for catalog.
  name: Premier Letters Catalog API
  slug: premierletters-com-catalog-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Config API from Premier Letters — 1 operation(s) for config.
  name: Premier Letters Config API
  slug: premierletters-com-config-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Orders API from Premier Letters — 3 operation(s) for orders.
  name: Premier Letters Orders API
  slug: premierletters-com-orders-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Payment API from Premier Letters — 1 operation(s) for payment.
  name: Premier Letters Payment API
  slug: premierletters-com-payment-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Preview API from Premier Letters — 1 operation(s) for preview.
  name: Premier Letters Preview API
  slug: premierletters-com-preview-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Styles API from Premier Letters — 1 operation(s) for styles.
  name: Premier Letters Styles API
  slug: premierletters-com-styles-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Validate API from Premier Letters — 1 operation(s) for validate.
  name: Premier Letters Validate API
  slug: premierletters-com-validate-api
- baseURL: https://www.premierletters.com
  baseurl_source: declared
  description: The Webhooks API from Premier Letters — 4 operation(s) for webhooks.
  name: Premier Letters Webhooks API
  slug: premierletters-com-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/premierletters-com/capabilities/premierletters-com-capability-edges.yml
  title: Premier Letters Business Capability Map
  type: CapabilityMap
  url: capabilities/premierletters-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/premierletters-com/agentic-access/premierletters-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/premierletters-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/rules/premierletters-com-rules.yml
  title: ''
  type: Spectral
  url: rules/premierletters-com-rules.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/json-ld/premierletters-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/premierletters-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/premierletters-com/vocabulary/premierletters-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/premierletters-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/premierletters-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/data-model/premierletters-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/premierletters-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/conventions/premierletters-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/premierletters-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/conventions/premierletters-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/premierletters-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/errors/premierletters-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/premierletters-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/premierletters-com/conformance/premierletters-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/premierletters-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/premierletters-com/llms/premierletters-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/premierletters-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/premierletters-com/mcp/premierletters-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/premierletters-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/premierletters-com/well-known/premierletters-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/premierletters-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/premierletters-com/hosts/premierletters-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/premierletters-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/premierletters-com/vendors/premierletters-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/premierletters-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.premierletters.com/settings/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.premierletters.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.premierletters.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.premierletters.com/affiliates/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.premierletters.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.premierletters.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.premierletters.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.premierletters.com/developers
- group: auth
  href: https://artifacts.apis.io/premierletters-com/authentication/premierletters-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/premierletters-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/premierletters-com/security/premierletters-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premierletters-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://premierletters.com/
created: '2026-11-21'
description: Premier Letters provides a service that writes and mails real handwritten letters, cards, and postcards using a pen‑plotter that physically inscribes ink on premium paper. Businesses can order at any scale—from single personalized notes to bulk campaigns—through a web UI or a REST API. The platform supports custom handwriting fonts, real stamps, and USPS delivery, targeting industries such as real‑estate, insurance, healthcare, home services, e‑commerce, and marketing agencies.
image: https://www.premierletters.com/opengraph-image?5651417cec805c84
json_schemas:
- name: Balance
  property_count: 8
  slug: premierletters-com-balance
- name: ConnectRequest
  property_count: 3
  slug: premierletters-com-connect-request
- name: OrderCreate
  property_count: 14
  slug: premierletters-com-order-create
- name: Order
  property_count: 10
  slug: premierletters-com-order
- name: PricingBreakdown
  property_count: 11
  slug: premierletters-com-pricing-breakdown
- name: WebhookEndpoint
  property_count: 6
  slug: premierletters-com-webhook-endpoint
jsonld:
- class_count: 14
  name: Premierletters Com Context
  property_count: 85
  slug: premierletters-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.premierletters.com.
  name: Premier Letters MCP Server
  slug: premierletters-com-mcp-yml
modified: '2026-11-21'
name: Premier Letters
nav: Providers
network: true
overview: 'Premier Letters publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent API, Auth API, Balance API, and 8 more. Tagged areas include Company, Handwritten, Mail, Real Paper, and Business.


  The Premier Letters catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Premier Letters'' developer surface includes support, signup flow, pricing, documentation, API reference, authentication, and 21 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Premier Letters API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: premierletters-com-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Premier Letters Authentication
  slug: premierletters-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Premier Letters Domain Security
  slug: premierletters-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: premierletters-com
tags:
- Company
- Handwritten
- Mail
- Real Paper
- Business
website: https://premierletters.com/
---
