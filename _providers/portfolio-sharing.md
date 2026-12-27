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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: PortfolioSharing Agentic Access
  operation_count: 13
  slug: portfolio-sharing-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.portfoliosharing.com
  baseurl_source: declared
  description: The Portfolios API from PortfolioSharing, for portfolios.
  name: PortfolioSharing Portfolios API
  slug: portfolio-sharing-portfolios-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/portfolio-sharing/capabilities/portfolio-sharing-capability-edges.yml
  title: PortfolioSharing Business Capability Map
  type: CapabilityMap
  url: capabilities/portfolio-sharing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portfolio-sharing/agentic-access/portfolio-sharing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portfolio-sharing-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/portfolio-sharing/rate-limits/portfolio-sharing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portfolio-sharing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portfolio-sharing/plans/portfolio-sharing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portfolio-sharing-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/rules/portfolio-sharing-rules.yml
  title: ''
  type: Spectral
  url: rules/portfolio-sharing-rules.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/json-ld/portfolio-sharing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portfolio-sharing-context.jsonld
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/vocabulary/portfolio-sharing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portfolio-sharing-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portfolio-sharing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/data-model/portfolio-sharing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portfolio-sharing-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portfolio-sharing/lifecycle/portfolio-sharing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/portfolio-sharing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/lifecycle/portfolio-sharing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/portfolio-sharing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/errors/portfolio-sharing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portfolio-sharing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portfolio-sharing/conformance/portfolio-sharing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portfolio-sharing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portfolio-sharing/llms/portfolio-sharing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portfolio-sharing-llms.txt
- group: agent
  href: https://artifacts.apis.io/portfolio-sharing/well-known/portfolio-sharing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portfolio-sharing-well-known.yml
- group: other
  href: https://artifacts.apis.io/portfolio-sharing/hosts/portfolio-sharing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portfolio-sharing-hosts.yml
- group: other
  href: https://artifacts.apis.io/portfolio-sharing/vendors/portfolio-sharing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portfolio-sharing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portfoliosharing.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portfoliosharing.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://api.portfoliosharing.com/
- group: auth
  href: https://artifacts.apis.io/portfolio-sharing/authentication/portfolio-sharing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portfolio-sharing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/portfolio-sharing/security/portfolio-sharing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portfolio-sharing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portfoliosharing.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.portfoliosharing.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://blog.portfoliosharing.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.portfoliosharing.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.portfoliosharing.com
- group: agent
  title: ''
  type: MCP
  url: https://mcp.portfoliosharing.com
created: '2026-12-04'
description: PortfolioSharing offers an investment portfolio tracking platform that lets users monitor holdings, performance, and dividend income, and optionally share their portfolios with other investors. The service provides tools for exploring portfolio data, connecting with a community of investors, and accessing detailed company information. It emphasizes a connected, transparent view of personal investments and supports sharing insights with peers.
image: https://www.portfoliosharing.com/og-image.png
jsonld:
- class_count: 1
  name: Portfolio Sharing Context
  property_count: 1
  slug: portfolio-sharing-context
layout: provider
modified: '2026-12-04'
name: PortfolioSharing
nav: Providers
network: true
overview: 'PortfolioSharing publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Portfolios API. Tagged areas include Portfolio Tracker, Investment App, Financial Data, Community Sharing, and Private Access.


  The PortfolioSharing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PortfolioSharing''s developer surface includes API reference, authentication, documentation, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: PortfolioSharing Plans Pricing
  plan_count: 3
  slug: portfolio-sharing-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: PortfolioSharing Rate Limits
  slug: portfolio-sharing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: PortfolioSharing API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: portfolio-sharing-rules
score:
  band: developing
  composite: 46.8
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
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
security:
- kind: authentication
  name: PortfolioSharing Authentication
  slug: portfolio-sharing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PortfolioSharing Domain Security
  slug: portfolio-sharing-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: portfolio-sharing-create-portfolio-and-record-transaction
  slug: portfolio-sharing-create-portfolio-and-record-transaction
  url: https://artifacts.apis.io/portfolio-sharing/skills/portfolio-sharing-create-portfolio-and-record-transaction.md
- name: portfolio-sharing-create-portfolio-record-transaction-get-va
  slug: portfolio-sharing-create-portfolio-record-transaction-get-va
  url: https://artifacts.apis.io/portfolio-sharing/skills/portfolio-sharing-create-portfolio-record-transaction-get-va.md
slug: portfolio-sharing
tags:
- Portfolio Tracker
- Investment App
- Financial Data
- Community Sharing
- Private Access
website: https://portfoliosharing.com
---
