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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ChatHome Agentic Access
  operation_count: 16
  slug: chathome-lu-agentic-access
  summary_line: 16 operations · 1 acting
api_count: 2
apis:
- baseURL: https://chathome.lu
  baseurl_source: declared
  description: 'Authenticated endpoint returning full property estimate reports, using the same contract and AI quota as the authenticated MCP get_price_estimate tool; accepts an X-API-Key header or the ChatHome MCP '
  name: ChatHome Protected Agent API
  slug: protected-agent-api
- baseURL: https://chathome.lu
  baseurl_source: declared
  description: MCP endpoint for AI agents.
  name: ChatHome Agents API
  slug: chathome-lu-agents-api
- baseURL: https://chathome.lu
  baseurl_source: declared
  description: Read one property.
  name: ChatHome Listings API
  slug: chathome-lu-listings-api
- baseURL: https://chathome.lu
  baseurl_source: declared
  conformant_ops: 4
  description: Luxembourg commune and national market intelligence.
  name: ChatHome Market data API
  slug: chathome-lu-market-data-api
- baseURL: https://chathome.lu
  baseurl_source: declared
  conformant_ops: 0
  description: Find properties.
  name: ChatHome Search API
  slug: chathome-lu-search-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/chathome-lu/capabilities/chathome-lu-capability-edges.yml
  title: ChatHome Business Capability Map
  type: CapabilityMap
  url: capabilities/chathome-lu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chathome-lu/agentic-access/chathome-lu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chathome-lu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chathome-lu/rate-limits/chathome-lu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chathome-lu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chathome-lu/plans/chathome-lu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chathome-lu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/rules/chathome-lu-rules.yml
  title: ''
  type: Spectral
  url: rules/chathome-lu-rules.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/json-ld/chathome-lu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chathome-lu-context.jsonld
- group: design
  href: https://artifacts.apis.io/chathome-lu/vocabulary/chathome-lu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chathome-lu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chathome-lu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/data-model/chathome-lu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chathome-lu-data-model.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/conventions/chathome-lu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chathome-lu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chathome-lu/scopes/chathome-lu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chathome-lu-scopes.yml
- group: operate
  href: https://artifacts.apis.io/chathome-lu/lifecycle/chathome-lu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chathome-lu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/lifecycle/chathome-lu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chathome-lu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/errors/chathome-lu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chathome-lu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/errors/chathome-lu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chathome-lu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chathome-lu/conformance/chathome-lu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chathome-lu-conformance.yml
- group: other
  href: https://artifacts.apis.io/chathome-lu/overlays/chathome-lu-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chathome-lu-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chathome-lu/llms/chathome-lu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chathome-lu-llms.txt
- group: other
  href: https://artifacts.apis.io/chathome-lu/a2a/chathome-lu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chathome-lu-a2a.yml
- group: build
  href: https://artifacts.apis.io/chathome-lu/mcp/chathome-lu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chathome-lu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chathome-lu/mcp/chathome-lu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chathome-lu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chathome-lu/well-known/chathome-lu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chathome-lu-well-known.yml
- group: other
  href: https://artifacts.apis.io/chathome-lu/hosts/chathome-lu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chathome-lu-hosts.yml
- group: other
  href: https://artifacts.apis.io/chathome-lu/vendors/chathome-lu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chathome-lu-vendors.yml
- group: build
  href: https://artifacts.apis.io/chathome-lu/packages/chathome-lu-packages.yml
  title: ''
  type: SDKs
  url: packages/chathome-lu-packages.yml
- group: build
  href: https://artifacts.apis.io/chathome-lu/packages/chathome-lu-packages.yml
  title: ''
  type: Packages
  url: packages/chathome-lu-packages.yml
- group: auth
  href: https://artifacts.apis.io/chathome-lu/authentication/chathome-lu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chathome-lu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chathome-lu/security/chathome-lu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chathome-lu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chathome.lu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chathome.lu/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://chathome.lu/en/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chathome.lu/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://chathome.lu/en/help
- group: company
  title: ''
  type: Blog
  url: https://chathome.lu/en/insights
- group: company
  title: ''
  type: Newsroom
  url: https://chathome.lu/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chathome-lu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chathome-lu
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chathome.lu/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chathome.lu/en/privacy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://chathome.lu/en/legal
- group: commercial
  href: https://artifacts.apis.io/chathome-lu/terms/chathome-lu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chathome-lu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chathome-lu/privacy/chathome-lu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chathome-lu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chathome-lu/eligibility/chathome-lu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chathome-lu-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chathome-lu/chathome-mcp
created: '2026-11-03'
description: ChatHome (chathome.lu) is an AI-native property search and decision-intelligence platform for buyers, renters and estate agents in Luxembourg and its cross-border commuter belt in France, Belgium and Germany. It combines conventional and natural-language listing search with commune-level market data, property valuation, risk analytics, commute and financial tools (mortgage, notary fees, buy-vs-rent). For developers and AI agents it publishes public JSON endpoints, an OpenAPI description, an llms.txt index, and an authenticated MCP server and A2A endpoint. The site is operated by AnalyticoTech, a SARL incorporated in France (per the chathome.lu Legal Notice).
image: https://chathome.lu/og-image.png
jsonld:
- class_count: 5
  name: Chathome Lu Context
  property_count: 33
  slug: chathome-lu-context
layout: provider
mcp_servers:
- description: Remote MCP server at chathome.lu over streamable HTTP requiring OAuth; 24 tools listed.
  name: ChatHome MCP Server
  slug: chathome
modified: '2026-11-03'
name: ChatHome
nav: Providers
network: true
overview: 'ChatHome publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Protected Agent API, Agents API, Listings API, and 2 more. Tagged areas include Company, Real Estate, Property Search, Luxembourg, and Housing.


  The ChatHome catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChatHome''s developer surface includes authentication, documentation, support, engineering blog, and 40 more developer resources.'
plans:
- name: ChatHome Plans Pricing
  plan_count: 3
  slug: chathome-lu-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: ChatHome Rate Limits
  slug: chathome-lu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ChatHome API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 4
  slug: chathome-lu-rules
scopes:
- name: ChatHome Scopes
  scope_count: 5
  slug: chathome-lu-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 59.4
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChatHome Authentication
  slug: chathome-lu-authentication
  summary_line: none/apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: ChatHome Domain Security
  slug: chathome-lu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: chathome-lu-estimate-a-property
  slug: chathome-lu-estimate-a-property
  url: https://artifacts.apis.io/chathome-lu/skills/chathome-lu-estimate-a-property.md
- name: chathome-lu-find-a-home
  slug: chathome-lu-find-a-home
  url: https://artifacts.apis.io/chathome-lu/skills/chathome-lu-find-a-home.md
- name: chathome-lu-plan-a-mortgage
  slug: chathome-lu-plan-a-mortgage
  url: https://artifacts.apis.io/chathome-lu/skills/chathome-lu-plan-a-mortgage.md
- name: chathome-lu-research-a-commune
  slug: chathome-lu-research-a-commune
  url: https://artifacts.apis.io/chathome-lu/skills/chathome-lu-research-a-commune.md
slug: chathome-lu
tags:
- Company
- Real Estate
- Property Search
- Luxembourg
- Housing
- Property Valuation
- AI Agents
- MCP
- A2A
website: https://chathome.lu/
---
