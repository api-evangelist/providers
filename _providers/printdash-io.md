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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Printdash Agentic Access
  operation_count: 9
  slug: printdash-io-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Printdash's remote MCP server (Streamable HTTP). Product, price, delivery and artwork-help tools are public; account, address, quote, cart, artwork upload and order tools need the customer's Printdash
  name: Printdash MCP Server
  slug: printdash-mcp-server
- baseURL: https://api.printdash.io/functions/v1/mcp
  baseurl_source: declared
  description: Artwork setup guides and a job's file requirements.
  name: Printdash Artwork API
  slug: printdash-io-artwork-api
- baseURL: https://api.printdash.io/functions/v1/mcp
  baseurl_source: declared
  description: Live products and their options.
  name: Printdash Catalogue API
  slug: printdash-io-catalogue-api
- baseURL: https://api.printdash.io/functions/v1/mcp
  baseurl_source: declared
  description: Exact prices from Printdash's pricing engine, and delivery within Australia.
  name: Printdash Pricing API
  slug: printdash-io-pricing-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/printdash-io/agentic-access/printdash-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printdash-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/printdash-io/rate-limits/printdash-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printdash-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printdash-io/plans/printdash-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printdash-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/rules/printdash-io-rules.yml
  title: ''
  type: Spectral
  url: rules/printdash-io-rules.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/json-ld/printdash-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/printdash-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/printdash-io/vocabulary/printdash-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/printdash-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/printdash-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/data-model/printdash-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/printdash-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/conventions/printdash-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/printdash-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/conventions/printdash-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/printdash-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/errors/printdash-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/printdash-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/printdash-io/conformance/printdash-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printdash-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/printdash-io/llms/printdash-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printdash-io-llms.txt
- group: build
  href: https://artifacts.apis.io/printdash-io/mcp/printdash-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/printdash-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/printdash-io/well-known/printdash-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printdash-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/printdash-io/hosts/printdash-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/printdash-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/printdash-io/integrations/printdash-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/printdash-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/printdash-io/vendors/printdash-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/printdash-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/printdash-io/authentication/printdash-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/printdash-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/printdash-io/security/printdash-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printdash-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://printdash.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://printdash.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://printdash.io/developers
- group: start
  title: ''
  type: SignUp
  url: https://printdash.io/signup
- group: start
  title: ''
  type: Login
  url: https://printdash.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://printdash.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://printdash.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://printdash.io/price-guide/index.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://printdash.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://printdash.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://printdash.io/privacy-policy
created: '2026-12-25'
description: Printdash (Printdash Pty Ltd) is an Australian online print shop that prints in Australia and delivers within Australia only, with instant, configuration-specific pricing in AUD including GST for business cards, flyers, brochures, booklets, stickers, labels, banners and signage. It publishes a remote MCP server (Streamable HTTP with OAuth 2.1 sign-in) that lets AI agents browse products, match options, price jobs, estimate delivery, check artwork, and, with a signed-in customer account, manage quotes, carts and orders, plus a plain-HTTP OpenAPI 3.1 description of the public catalogue, artwork and pricing tools.
image: https://printdash.io/og/printdash-og.png
jsonld:
- class_count: 1
  name: Printdash Io Context
  property_count: 2
  slug: printdash-io-context
layout: provider
mcp_servers:
- description: Printdash runs an official remote MCP server (Streamable HTTP) at https://api.printdash.io/functions/v1/mcp, documented on its developers page and in llms.txt. initialize and tools/list were called an
  name: Printdash MCP Server
  slug: printdash
modified: '2026-12-25'
name: Printdash
nav: Providers
network: true
overview: 'Printdash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Artwork API, Catalogue API, Pricing API, and 1 more. Tagged areas include Company, Printing, Print on Demand, E-Commerce, and MCP.


  The Printdash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Printdash''s developer surface includes authentication, documentation, signup flow, pricing, and 27 more developer resources.'
plans:
- name: Printdash Plans Pricing
  plan_count: 4
  slug: printdash-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Printdash Rate Limits
  slug: printdash-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Printdash API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: printdash-io-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Printdash Authentication
  slug: printdash-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Printdash Domain Security
  slug: printdash-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: check-artwork-requirements
  slug: printdash-io-check-artwork-requirements
  url: https://artifacts.apis.io/printdash-io/skills/printdash-io-check-artwork-requirements.md
- name: price-a-print-job
  slug: printdash-io-price-a-print-job
  url: https://artifacts.apis.io/printdash-io/skills/printdash-io-price-a-print-job.md
slug: printdash-io
tags:
- Company
- Printing
- Print on Demand
- E-Commerce
- MCP
- AI Agents
- Pricing
- Australia
website: https://printdash.io/
---
