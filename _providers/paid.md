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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The agents API from Paid — 3 operation(s) for agents.
  name: Paid Agents API
  slug: paid-agents-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The analyticsExperimental API from Paid — 3 operation(s) for analyticsexperimental.
  name: Paid Analytics Experimental API
  slug: paid-analyticsexperimental-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The checkouts API from Paid — 2 operation(s) for checkouts.
  name: Paid Checkouts API
  slug: paid-checkouts-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The contacts API from Paid — 5 operation(s) for contacts.
  name: Paid Contacts API
  slug: paid-contacts-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The costs API from Paid — 1 operation(s) for costs.
  name: Paid Costs API
  slug: paid-costs-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The credits API from Paid — 2 operation(s) for credits.
  name: Paid Credits API
  slug: paid-credits-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customer-groups API from Paid — 3 operation(s) for customer-groups.
  name: Paid Customer Groups API
  slug: paid-customer-groups-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customer-portals API from Paid — 1 operation(s) for customer-portals.
  name: Paid Customer Portals API
  slug: paid-customer-portals-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The customers API from Paid — 22 operation(s) for customers.
  name: Paid Customers API
  slug: paid-customers-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customViewsExperimental API from Paid — 6 operation(s) for customviewsexperimental.
  name: Paid Custom Views Experimental API
  slug: paid-customviewsexperimental-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The invoices API from Paid — 3 operation(s) for invoices.
  name: Paid Invoices API
  slug: paid-invoices-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The orders API from Paid — 14 operation(s) for orders.
  name: Paid Orders API
  slug: paid-orders-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The orders > lines API from Paid — 1 operation(s) for orders > lines.
  name: Paid orders > lines API
  slug: paid-orders-lines-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The plans API from Paid — 12 operation(s) for plans.
  name: Paid Plans API
  slug: paid-plans-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The pricing API from Paid — 2 operation(s) for pricing.
  name: Paid Pricing API
  slug: paid-pricing-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The products API from Paid — 5 operation(s) for products.
  name: Paid Products API
  slug: paid-products-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The signals API from Paid — 1 operation(s) for signals.
  name: Paid Signals API
  slug: paid-signals-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The traces API from Paid — 1 operation(s) for traces.
  name: Paid Traces API
  slug: paid-traces-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The usage API from Paid — 3 operation(s) for usage.
  name: Paid Usage API
  slug: paid-usage-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The value-models API from Paid — 4 operation(s) for value-models.
  name: Paid Value Models API
  slug: paid-value-models-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The value-receipts API from Paid — 9 operation(s) for value-receipts.
  name: Paid Value Receipts API
  slug: paid-value-receipts-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The webhooks API from Paid — 4 operation(s) for webhooks.
  name: Paid Webhooks API
  slug: paid-webhooks-api
artifact_total: 52
asyncapis:
- description: ''
  name: Paid Webhooks
  slug: paid-webhooks
collections:
- collection_type: open
  name: API Reference agents API
  slug: open-paid-agents-api
- collection_type: open
  name: API Reference agents analyticsExperimental API
  slug: open-paid-analyticsexperimental-api
- collection_type: open
  name: API Reference agents checkouts API
  slug: open-paid-checkouts-api
- collection_type: open
  name: API Reference agents contacts API
  slug: open-paid-contacts-api
- collection_type: open
  name: API Reference agents costs API
  slug: open-paid-costs-api
- collection_type: open
  name: API Reference agents credits API
  slug: open-paid-credits-api
- collection_type: open
  name: API Reference agents customer-groups API
  slug: open-paid-customer-groups-api
- collection_type: open
  name: API Reference agents customer-portals API
  slug: open-paid-customer-portals-api
- collection_type: open
  name: API Reference agents customers API
  slug: open-paid-customers-api
- collection_type: open
  name: API Reference agents customViewsExperimental API
  slug: open-paid-customviewsexperimental-api
- collection_type: open
  name: API Reference agents invoices API
  slug: open-paid-invoices-api
- collection_type: open
  name: API Reference agents orders API
  slug: open-paid-orders-api
- collection_type: open
  name: API Reference agents orders > lines API
  slug: open-paid-orders-lines-api
- collection_type: open
  name: API Reference agents plans API
  slug: open-paid-plans-api
- collection_type: open
  name: API Reference agents pricing API
  slug: open-paid-pricing-api
- collection_type: open
  name: API Reference agents products API
  slug: open-paid-products-api
- collection_type: open
  name: API Reference agents signals API
  slug: open-paid-signals-api
- collection_type: open
  name: API Reference agents traces API
  slug: open-paid-traces-api
- collection_type: open
  name: API Reference agents usage API
  slug: open-paid-usage-api
- collection_type: open
  name: API Reference agents value-models API
  slug: open-paid-value-models-api
- collection_type: open
  name: API Reference agents value-receipts API
  slug: open-paid-value-receipts-api
- collection_type: open
  name: API Reference agents webhooks API
  slug: open-paid-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/paid/plans/paid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paid-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://paid.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/paid/capabilities/paid-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/paid-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/paid/overlays/paid-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paid-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://paid.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paid.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paid.ai/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paid.ai/documentation/getting-started/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.paid.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://paid.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://paid.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paid-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paid.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paid.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/paid/authentication/paid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paid/security/paid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paid-domain-security.yml
- group: build
  href: https://artifacts.apis.io/paid/packages/paid-packages.yml
  title: ''
  type: Packages
  url: packages/paid-packages.yml
- group: build
  href: https://artifacts.apis.io/paid/packages/paid-packages.yml
  title: ''
  type: SDKs
  url: packages/paid-packages.yml
- group: build
  href: https://artifacts.apis.io/paid/cli/paid-cli.yml
  title: ''
  type: CLI
  url: cli/paid-cli.yml
- group: design
  href: https://artifacts.apis.io/paid/components/paid-components.yml
  title: ''
  type: Components
  url: components/paid-components.yml
- group: agent
  href: https://artifacts.apis.io/paid/well-known/paid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/paid/mcp/paid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paid/llms/paid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paid-llms.txt
- group: design
  href: https://artifacts.apis.io/paid/conformance/paid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paid-conformance.yml
- group: design
  href: https://artifacts.apis.io/paid/errors/paid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paid/lifecycle/paid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paid/conventions/paid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paid-conventions.yml
- group: design
  href: https://artifacts.apis.io/paid/data-model/paid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paid-data-model.yml
- group: start
  href: https://artifacts.apis.io/paid/sandbox/paid-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paid-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paid/asyncapi/paid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paid-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/paid/terms/paid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paid/privacy/paid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paid/eligibility/paid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paid/ai-preferences/paid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paid/data-license/paid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paid-data-license.yml
created: '2026-07-17'
description: Paid (paid.ai) is the monetization platform for AI agents. It gives teams that build and sell AI agents the pricing, billing, and margin infrastructure to charge with flexible models — credits, usage-based, seat-based, and outcome-based pricing — while tracking the AI costs and delivered value behind every customer. Paid exposes a REST API (v1 and v2 on api.agentpaid.io), first-party SDKs for Node, Python, Go, and Java, a CLI, embeddable UI components, billing webhooks, an agent skill, and a hosted MCP server. Backed by EQT Ventures, Lightspeed Venture Partners, Seedcamp, and Techstars.
finops:
- has_sources: true
  method: derived
  name: Paid Finops
  primary_unit: subscription
  service_category: ''
  slug: paid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paid.png
layout: provider
mcp_servers:
- description: Paid publishes a hosted, remote MCP server over its documentation surface for AI clients (Claude Code, Cursor, etc.); it also drives conversational custom-view generation over the Paid platform.
  name: Paid MCP Server
  slug: paid-mcp-yml
modified: '2026-10-06'
name: Paid
nav: Providers
network: true
overview: 'Paid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agents API, Analytics Experimental API, Checkouts API, and 19 more. Tagged areas include Company, Artificial Intelligence, Billing, Monetization, and Payments.


  The Paid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paid''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, authentication, and 30 more developer resources.'
plans:
- name: Paid Plans Pricing
  plan_count: 5
  slug: paid-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Paid API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 9
  slug: paid-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 58.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.51
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 81.0
    discoverability: 81.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 18.2
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/paid/paid-2026-08-07T191309.png
security:
- kind: authentication
  name: Paid Authentication
  slug: paid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paid Domain Security
  slug: paid-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: paid-cli
  slug: paid-cli-SKILL
slug: paid
tags:
- Company
- Artificial Intelligence
- Billing
- Monetization
- Payments
- Usage-Based Pricing
- AI Agents
- FinOps
website: https://paid.ai/
---
