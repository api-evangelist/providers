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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: alphayou-net Agentic Access
  operation_count: 23
  slug: alphayou-net-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 3
apis:
- baseURL: https://api.alphayou.net
  baseurl_source: declared
  description: The AlphaYou API from alphayou-net — 13 operation(s) for alphayou.
  name: alphayou-net Alpha You API
  slug: alphayou-net-alphayou-api
- baseURL: https://app.alphayou.net
  baseurl_source: declared
  description: Baskets and the consensus vault.
  name: alphayou-net Products API
  slug: alphayou-net-products-api
- baseURL: https://app.alphayou.net
  baseurl_source: declared
  description: Scored Hyperliquid traders and their positions.
  name: alphayou-net Traders API
  slug: alphayou-net-traders-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/alphayou-net/capabilities/alphayou-net-capability-edges.yml
  title: alphayou-net Business Capability Map
  type: CapabilityMap
  url: capabilities/alphayou-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/json-ld/alphayou-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alphayou-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/alphayou-net/data-model/alphayou-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alphayou-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/mcp/alphayou-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alphayou-net-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/packages/alphayou-net-packages.yml
  title: ''
  type: SDKs
  url: packages/alphayou-net-packages.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/packages/alphayou-net-packages.yml
  title: ''
  type: Packages
  url: packages/alphayou-net-packages.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/agentic-access/alphayou-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alphayou-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/plans/alphayou-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphayou-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/rules/alphayou-net-rules.yml
  title: ''
  type: Spectral
  url: rules/alphayou-net-rules.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/vocabulary/alphayou-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alphayou-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/errors/alphayou-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alphayou-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/conformance/alphayou-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphayou-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/llms/alphayou-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphayou-net-llms.txt
- group: other
  href: https://artifacts.apis.io/alphayou-net/hosts/alphayou-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphayou-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/vendors/alphayou-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphayou-net-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://alphayou.net/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.alphayou.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.alphayou.net/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://alphayou.net/news
- group: other
  title: ''
  type: Leadership
  url: https://alphayou.net/ticker/team
- group: company
  title: ''
  type: Blog
  url: https://app.alphayou.net/blog
- group: docs
  title: ''
  type: APIReference
  url: https://alphayou.net/developers
- group: auth
  href: https://artifacts.apis.io/alphayou-net/authentication/alphayou-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphayou-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphayou-net/security/alphayou-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphayou-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphayou.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://alphayou.net/pricing
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/plans/alphayou-net-api-plans.yml
  title: ''
  type: Plans
  url: plans/alphayou-net-api-plans.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.alphayou.net/api/v1/mcp
- group: agent
  href: https://artifacts.apis.io/alphayou-net/mcp/alphayou-net-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/alphayou-net-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/terms/alphayou-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphayou-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/privacy/alphayou-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphayou-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/eligibility/alphayou-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphayou-net-eligibility.yml
created: '2026-10-29'
description: AlphaYou provides US stock research and Hyperliquid trading tools, offering smart money alerts, insider tracking, and market analytics. The platform aggregates data on stocks, influencers, politicians, and institutional investors, delivering actionable insights for traders and investors. Users can set up custom alerts, explore detailed stock reports, and follow top traders to inform their strategies.
image: https://alphayou.net/opengraph-image
json_schemas:
- name: TraderDetail
  property_count: 1
  slug: alphayou-net-trader-detail
- name: TraderFeed
  property_count: 4
  slug: alphayou-net-trader-feed
- name: TraderMeta
  property_count: 4
  slug: alphayou-net-trader-meta
jsonld:
- class_count: 5
  name: Alphayou Net Context
  property_count: 39
  slug: alphayou-net-context
layout: provider
mcp_servers:
- description: Hosted MCP server (Bearer API key)
  name: alphayou-net MCP Server
  slug: mcp
modified: '2026-10-29'
name: alphayou-net
nav: Providers
network: true
overview: 'alphayou-net publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Alpha You API, Products API, and Traders API. Tagged areas include Finance, Stock Research, Trading Tools, Market Analytics, and Alerts.


  The alphayou-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  alphayou-net''s developer surface includes engineering blog, API reference, authentication, pricing, and 29 more developer resources.'
plans:
- name: alphayou-net Api Plans
  plan_count: 3
  slug: alphayou-net-api-plans
- name: alphayou-net Plans Pricing
  plan_count: 2
  slug: alphayou-net-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: alphayou-net API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: alphayou-net-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.59
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 29.7
    discoverability: 83.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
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
    score: 24.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alphayou-net/alphayou-net-2026-11-03T120720.png
security:
- kind: authentication
  name: alphayou-net Authentication
  slug: alphayou-net-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: alphayou-net Domain Security
  slug: alphayou-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: alphayou-net-getting_started
slug: alphayou-net
tags:
- Finance
- Stock Research
- Trading Tools
- Market Analytics
- Alerts
website: https://alphayou.net/
---
