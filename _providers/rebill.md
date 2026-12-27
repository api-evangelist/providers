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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.rebill.com
  baseurl_source: declared
  description: The Rebill REST API lets developers manage payments, products, plans, subscriptions, customers, cards, addresses, coupons, payment links, checkout sessions, refunds, FX rates, team members and webhook
  name: Rebill API
  slug: rebill-api
- description: A hosted, read-only Model Context Protocol server (Streamable HTTP) that indexes the Rebill documentation so coding agents and IDEs can search API reference, SDK guides and quickstarts; it does not ca
  name: Rebill Docs MCP Server
  slug: rebill-docs-mcp
artifact_total: 19
asyncapis:
- description: ''
  name: Rebill Webhooks
  slug: rebill-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/rebill/rate-limits/rebill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rebill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rebill/plans/rebill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rebill-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rebill/rules/rebill-rules.yml
  title: ''
  type: Spectral
  url: rules/rebill-rules.yml
- group: design
  href: https://artifacts.apis.io/rebill/json-ld/rebill-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebill-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebill/vocabulary/rebill-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebill-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rebill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebill/asyncapi/rebill-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rebill-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rebill/data-model/rebill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebill-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rebill/changelog/rebill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rebill-changelog.yml
- group: design
  href: https://artifacts.apis.io/rebill/conventions/rebill-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rebill-conventions.yml
- group: design
  href: https://artifacts.apis.io/rebill/conventions/rebill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rebill-conventions.yml
- group: start
  href: https://artifacts.apis.io/rebill/sandbox/rebill-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rebill-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rebill/authentication/rebill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebill-authentication.yml
- group: design
  href: https://artifacts.apis.io/rebill/lifecycle/rebill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rebill-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/rebill/errors/rebill-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/rebill-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/rebill/errors/rebill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rebill/conformance/rebill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebill-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rebill/llms/rebill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebill-llms.txt
- group: build
  href: https://artifacts.apis.io/rebill/mcp/rebill-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rebill-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rebill/mcp/rebill-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rebill-mcp.yml
- group: other
  href: https://artifacts.apis.io/rebill/hosts/rebill-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebill-hosts.yml
- group: build
  href: https://artifacts.apis.io/rebill/integrations/rebill-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rebill-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rebill/vendors/rebill-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rebill-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rebill/security/rebill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebill.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rebill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rebill.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rebill.com/sdk/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.rebill.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://product.rebill.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rebill.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebill.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rebill.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rebill.com/
- group: operate
  title: ''
  type: Support
  url: https://support.rebill.com/
- group: start
  title: ''
  type: SignUp
  url: https://start.rebill.com/signup
- group: start
  title: ''
  type: Login
  url: https://my.rebill.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rebillto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rebill
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/rebillTeam
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC-9RbM65SPnmE4h5xJiohEQ
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rebill.com/privacy-policy
created: '2026-12-23'
description: Rebill is a payments and financial infrastructure platform for the Americas, focused on Latin America. Merchants and platforms use it to accept local payment methods and cards, offer installments, run recurring subscriptions, create payment links and hosted checkouts, manage customers, refunds and webhooks, and operate across markets through one REST API, a JavaScript SDK with web components, a Make no-code module and a hosted documentation MCP server. Backed by Y Combinator.
image: https://cdn.sanity.io/images/gvdmyzx4/production/64ba7824e9e1c2236485f20053f63aede62a975a-2400x1200.png
json_schemas:
- name: PostV3CheckoutRequest
  property_count: 14
  slug: rebill-post-v3-checkout-request
- name: PostV3CustomersResponse
  property_count: 9
  slug: rebill-post-v3-customers-response
- name: PostV3PaymentLinksResponse
  property_count: 18
  slug: rebill-post-v3-payment-links-response
- name: PostV3PlansRequest
  property_count: 10
  slug: rebill-post-v3-plans-request
- name: PostV3PlansResponse
  property_count: 13
  slug: rebill-post-v3-plans-response
- name: PostV3SessionsCheckoutRequestRequest
  property_count: 14
  slug: rebill-post-v3-sessions-checkout-request-request
jsonld:
- class_count: 22
  name: Rebill Context
  property_count: 63
  slug: rebill-context
layout: provider
mcp_servers:
- description: Hosted, read-only documentation MCP server (server id rebill-docs). It indexes the docs.rebill.com content for search; per the docs it does not call the Rebill API with a secret key or execute payment
  name: Rebill Docs MCP Server
  slug: rebill-docs-mcp-server
modified: '2026-12-23'
name: Rebill
nav: Providers
network: true
overview: 'Rebill is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Subscription, Recurring Billing, and Checkout.


  The Rebill catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rebill''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: Rebill Plans Pricing
  plan_count: 19
  slug: rebill-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 6
  name: Rebill Rate Limits
  slug: rebill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Rebill API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rebill-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    base: 53.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rebill Authentication
  slug: rebill-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rebill Domain Security
  slug: rebill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: rebill-create-and-delete-payment-link
  slug: rebill-create-and-delete-payment-link
  url: https://artifacts.apis.io/rebill/skills/rebill-create-and-delete-payment-link.md
- name: rebill-create-and-update-plan
  slug: rebill-create-and-update-plan
  url: https://artifacts.apis.io/rebill/skills/rebill-create-and-update-plan.md
- name: rebill-webhooks-register-and-test
  slug: rebill-webhooks-register-and-test
  url: https://artifacts.apis.io/rebill/skills/rebill-webhooks-register-and-test.md
slug: rebill
tags:
- Company
- Payments
- Subscription
- Recurring Billing
- Checkout
- Latin America
- Fintech
- Payment Links
website: https://www.rebill.com
---
