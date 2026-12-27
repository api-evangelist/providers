---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Anonymous, publicly callable MCP server on binske's direct-to-consumer storefront host implementing the Universal Commerce Protocol shopping service. A live JSON-RPC 2.0 tools/list returned 13 tools w
  name: binske Storefront Commerce API (UCP / MCP)
  slug: binske-storefront-commerce-api-ucp-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/binske/security/binske-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binske-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://binske.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shopbinske.com/agents.md
- group: agent
  href: https://artifacts.apis.io/binske/mcp/binske-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/binske-mcp.yml
- group: agent
  href: https://artifacts.apis.io/binske/llms/binske-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binske-llms.txt
- group: agent
  href: https://artifacts.apis.io/binske/well-known/binske-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/binske-well-known.yml
- group: auth
  href: https://artifacts.apis.io/binske/authentication/binske-authentication.yml
  title: ''
  type: Authentication
  url: authentication/binske-authentication.yml
- group: auth
  href: https://artifacts.apis.io/binske/scopes/binske-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/binske-scopes.yml
- group: design
  href: https://artifacts.apis.io/binske/conventions/binske-conventions.yml
  title: ''
  type: Conventions
  url: conventions/binske-conventions.yml
- group: design
  href: https://artifacts.apis.io/binske/conventions/binske-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/binske-conventions.yml
- group: design
  href: https://artifacts.apis.io/binske/conformance/binske-conformance.yml
  title: ''
  type: Conformance
  url: conformance/binske-conformance.yml
- group: design
  href: https://artifacts.apis.io/binske/lifecycle/binske-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/binske-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/binske/data-model/binske-data-model.yml
  title: ''
  type: DataModel
  url: data-model/binske-data-model.yml
- group: agent
  href: https://artifacts.apis.io/binske/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://binske.com/explore/
- group: company
  title: ''
  type: BlogRSS
  url: https://binske.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://binske.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://binske.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://binske.com/privacy-policy/
- group: other
  title: ''
  type: Store
  url: https://shopbinske.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/binske_stock/
- group: commercial
  href: https://artifacts.apis.io/binske/terms/binske-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binske-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binske/privacy/binske-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binske-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/binske/eligibility/binske-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binske-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/binske/data-license/binske-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binske-data-license.yml
created: '2026-08-07'
description: binske is a Colorado-born premium cannabis brand founded in 2015, producing flower and pre-rolls, live resin and live hash rosin concentrates, vape carts and all-in-ones, and edibles including chocolate bars and fruit gummies, sold through licensed dispensaries as a multi-state brand across Colorado, Florida, Michigan, New Jersey, New York and Washington. The company develops proprietary genetics with ONI Seed Co. and built its chocolate line around rare white cacao sourced in Peru, with packaging art by UK artist Martin O'Neill. binske operates no developer program and publishes no API of its own; its only machine-callable surface is the Shopify-native Universal Commerce Protocol MCP endpoint served from its direct-to-consumer storefront at shopbinske.com, which exposes catalog search, cart and checkout to agents and requires explicit human approval before payment.
image: https://binske.com/wp-content/uploads/2026/01/favicon-300x300.png
layout: provider
mcp_servers:
- description: Anonymous, publicly reachable MCP server on binske's own storefront host (shopbinske.com), exposing the Universal Commerce Protocol (UCP) shopping service. A JSON-RPC 2.0 `tools/list` call returned 20
  name: binske Storefront Commerce MCP Server
  slug: binske-storefront-commerce-mcp-server
- description: ''
  name: Binske MCP Server
  slug: binske-mcp-tools-json
modified: '2026-08-07'
name: Binske
nav: Providers
network: true
overview: 'Binske is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Consumer Packaged Goods, Direct to Consumer, E-Commerce, and Retail.


  Binske''s developer surface includes documentation, authentication, engineering blog, support, and 21 more developer resources.'
random_paper: 36
scopes:
- name: Binske Scopes
  scope_count: 4
  slug: binske-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 21.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binske/binske-2026-08-07T162438.png
security:
- kind: authentication
  name: Binske Authentication
  slug: binske-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Binske Domain Security
  slug: binske-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: binske-agent-commerce
  slug: binske-agent-commerce
  url: https://artifacts.apis.io/binske/skills/binske-agent-commerce.md
slug: binske
tags:
- Cannabis
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Retail
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Storefront
website: https://binske.com/
---
