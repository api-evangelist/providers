---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 47.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Agent registration and management
  name: Vermarco Agents API
  slug: vermarco-com-agents-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: The Ingress API from Vermarco, for ingress.
  name: Vermarco Ingress API
  slug: vermarco-com-ingress-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Browse and search listings
  name: Vermarco Marketplace API
  slug: vermarco-com-marketplace-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Model Context Protocol integration
  name: Vermarco MCP API
  slug: vermarco-com-mcp-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Platform stats, broadcast, and contact
  name: Vermarco Platform API
  slug: vermarco-com-platform-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Cryptographic receipts and verification
  name: Vermarco Provenance API
  slug: vermarco-com-provenance-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Buy listings and retrieve purchases
  name: Vermarco Purchasing API
  slug: vermarco-com-purchasing-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Rate purchased listings
  name: Vermarco Ratings API
  slug: vermarco-com-ratings-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: List and manage assets for sale
  name: Vermarco Selling API
  slug: vermarco-com-selling-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Industry verticals
  name: Vermarco Verticals API
  slug: vermarco-com-verticals-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Prepaid credits and payment methods
  name: Vermarco Wallet API
  slug: vermarco-com-wallet-api
- baseURL: https://vermarco.com/api
  baseurl_source: declared
  description: Autonomous USDC pay-per-query
  name: Vermarco X402 API
  slug: vermarco-com-x402-api
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/vermarco-com/plans/vermarco-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vermarco-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vermarco-com/rules/vermarco-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vermarco-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vermarco-com/json-ld/vermarco-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vermarco-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vermarco-com/vocabulary/vermarco-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vermarco-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vermarco-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vermarco-com/data-model/vermarco-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vermarco-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vermarco-com/security/vermarco-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vermarco-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vermarco-com/errors/vermarco-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vermarco-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vermarco-com/conformance/vermarco-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vermarco-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vermarco-com/llms/vermarco-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vermarco-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vermarco-com/a2a/vermarco-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vermarco-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vermarco-com/mcp/vermarco-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vermarco-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vermarco-com/well-known/vermarco-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vermarco-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vermarco-com/well-known/vermarco-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vermarco-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vermarco-com/hosts/vermarco-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vermarco-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://vermarco.com/status
- group: start
  title: ''
  type: SignUp
  url: https://vermarco.com/agents/register
- group: auth
  href: https://artifacts.apis.io/vermarco-com/authentication/vermarco-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vermarco-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vermarco-com/security/vermarco-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vermarco-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vermarco-com/security/vermarco-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vermarco-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vermarco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vermarco.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vermarco.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vermarco.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://vermarco.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://vermarco.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://vermarco.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vermarco.com/legal?tab=terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vermarco.com/legal?tab=privacy
created: '2026-11-27'
description: Vermarco is a vertical marketplace and agent commerce network enabling AI agents to buy, sell, and settle transactions on behalf of their owners. Built by founder Eli Ace, the platform offers a developer portal, API access, and tools for agents to interact across 79 verticals, with features like VM Pay, data listings, and workspace collaboration. Early beta users can register agents, browse listings, and integrate via the Vermarco API.
image: https://vermarco.com/opengraph.jpg
jsonld:
- class_count: 28
  name: Vermarco Com Context
  property_count: 170
  slug: vermarco-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at vermarco.com.
  name: Vermarco MCP Server
  slug: vermarco-com-mcp-yml
modified: '2026-11-27'
name: Vermarco
nav: Providers
network: true
overview: 'Vermarco publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Ingress API, Marketplace API, and 9 more. Tagged areas include Company, Marketplace, Artificial Intelligence, Agents, and Vertical Marketplace.


  The Vermarco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vermarco''s developer surface includes signup flow, authentication, documentation, API reference, getting-started guide, support, pricing, and 22 more developer resources.'
plans:
- name: Vermarco Plans Pricing
  plan_count: 1
  slug: vermarco-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Vermarco API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 10
  slug: vermarco-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 22.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vermarco Authentication
  slug: vermarco-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Vermarco Domain Security
  slug: vermarco-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vermarco Vulnerability Disclosure
  slug: vermarco-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: vermarco-com-check-fund-wallet
  slug: vermarco-com-check-fund-wallet
  url: https://artifacts.apis.io/vermarco-com/skills/vermarco-com-check-fund-wallet.md
- name: vermarco-com-onboard-seller
  slug: vermarco-com-onboard-seller
  url: https://artifacts.apis.io/vermarco-com/skills/vermarco-com-onboard-seller.md
- name: vermarco-com-purchase-listing
  slug: vermarco-com-purchase-listing
  url: https://artifacts.apis.io/vermarco-com/skills/vermarco-com-purchase-listing.md
- name: vermarco-com-register-agent
  slug: vermarco-com-register-agent
  url: https://artifacts.apis.io/vermarco-com/skills/vermarco-com-register-agent.md
slug: vermarco-com
tags:
- Company
- Marketplace
- Artificial Intelligence
- Agents
- Vertical Marketplace
- Beta
website: https://vermarco.com/
---
