---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Zentria Flow Agentic Access
  operation_count: 19
  slug: zentriaflow-com-agentic-access
  summary_line: 19 operations · 7 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://zentriaflow.com
  baseurl_source: declared
  description: 'No API key. Tariff check: 60 requests an hour per IP address. HTS search and tariff calendar: 600 requests an hour per IP address, shared by the two. Both are counted over a rolling 60 minutes (bulk: '
  name: Zentria Flow Free tools API
  slug: zentriaflow-com-free-tools-api
- baseURL: https://api.zentriaflow.com/api/v1
  baseurl_source: declared
  description: 'API key in `X-API-Key` or `Authorization: Bearer`. Quota per plan, see `x-rate-limits`.'
  name: Zentria Flow Keyed API
  slug: zentriaflow-com-keyed-api-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/zentriaflow-com/capabilities/zentriaflow-com-capability-edges.yml
  title: Zentria Flow Business Capability Map
  type: CapabilityMap
  url: capabilities/zentriaflow-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/zentriaflow-com/rate-limits/zentriaflow-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zentriaflow-com-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/zentriaflow-com/changelog/zentriaflow-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zentriaflow-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/conventions/zentriaflow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zentriaflow-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/zentriaflow-com/mcp/zentriaflow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zentriaflow-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/zentriaflow-com/integrations/zentriaflow-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zentriaflow-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/zentriaflow-com/packages/zentriaflow-com-packages.yml
  title: ''
  type: SDKs
  url: packages/zentriaflow-com-packages.yml
- group: build
  href: https://artifacts.apis.io/zentriaflow-com/packages/zentriaflow-com-packages.yml
  title: ''
  type: Packages
  url: packages/zentriaflow-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/zentriaflow-com/well-known/zentriaflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zentriaflow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zentriaflow-com/well-known/zentriaflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zentriaflow-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zentriaflow-com/security/zentriaflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zentriaflow-com-vulnerability-disclosure.yml
- group: other
  title: ''
  type: APICatalog
  url: https://zentriaflow.com/.well-known/api-catalog
- group: auth
  title: ''
  type: Security
  url: https://zentriaflow.com/.well-known/security.txt
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/zentria-flow/
- group: build
  title: ''
  type: CLI
  url: https://github.com/orhansavash/zentria-flow-python#readme
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/orhansavash/zentria-flow-python
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/orhansavash/zentria-flow-mcp
- group: other
  title: ''
  type: x-google-sheets
  url: https://zentriaflow.com/google-sheets
- group: operate
  title: ''
  type: Support
  url: https://zentriaflow.com/contact
- group: agent
  href: https://artifacts.apis.io/zentriaflow-com/agentic-access/zentriaflow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zentriaflow-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zentriaflow-com/plans/zentriaflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zentriaflow-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/rules/zentriaflow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zentriaflow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/json-ld/zentriaflow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zentriaflow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/vocabulary/zentriaflow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zentriaflow-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zentriaflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/data-model/zentriaflow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zentriaflow-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zentriaflow.com/trust
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/errors/zentriaflow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zentriaflow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zentriaflow-com/conformance/zentriaflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zentriaflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zentriaflow-com/llms/zentriaflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zentriaflow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zentriaflow-com/hosts/zentriaflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zentriaflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zentriaflow-com/vendors/zentriaflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zentriaflow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zentriaflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zentriaflow.com/privacy
- group: start
  title: ''
  type: Login
  url: https://zentriaflow.com/login
- group: auth
  href: https://artifacts.apis.io/zentriaflow-com/authentication/zentriaflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zentriaflow-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zentriaflow-com/security/zentriaflow-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zentriaflow-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zentriaflow-com/security/zentriaflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zentriaflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zentriaflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://zentriaflow.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://zentriaflow.com/developers
- group: company
  title: ''
  type: Blog
  url: https://zentriaflow.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zentriaflow.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://zentriaflow.com/developers#quickstart
- group: build
  title: ''
  type: Integrations
  url: https://zentriaflow.com/integrations
created: '2026-11-16'
description: Zentria Flow provides a cloud‑based platform that helps importers calculate landed cost, tariffs, duties and HS codes for products shipped to the United States and other markets. The service offers a REST API for programmatic access to tariff lookup, bulk HS‑code classification, duty‑rate calculations and trade‑compliance data, as well as web tools for manual cost estimation. It supports integrations with e‑commerce platforms such as Shopify and WooCommerce, and offers a developer hub with API keys, OpenAPI documentation, pricing plans, and a blog with trade‑policy guidance.
image: https://zentriaflow.com/zentria-og.png?v=2
json_schemas:
- name: LandedCost
  property_count: 44
  slug: zentriaflow-com-landed-cost
- name: TariffCheckResult
  property_count: 23
  slug: zentriaflow-com-tariff-check-result
- name: TariffLayers
  property_count: 21
  slug: zentriaflow-com-tariff-layers
- name: WatchAddRequest
  property_count: 11
  slug: zentriaflow-com-watch-add-request
- name: WatchChange
  property_count: 21
  slug: zentriaflow-com-watch-change
- name: WatchItem
  property_count: 23
  slug: zentriaflow-com-watch-item
jsonld:
- class_count: 40
  name: Zentriaflow Com Context
  property_count: 208
  slug: zentriaflow-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at zentriaflow.com; 5 tools listed.
  name: Zentria Flow MCP server
  slug: zentria-flow-mcp-server
modified: '2026-12-03'
name: Zentria Flow
nav: Providers
network: true
overview: 'Zentria Flow publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Free tools API and Keyed API. Tagged areas include Company, Import, Tariffs, and Landed Cost.


  The Zentria Flow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zentria Flow''s developer surface includes changelog, SDKs, CLI, support, authentication, documentation, API reference, and 38 more developer resources.'
plans:
- name: Zentria Flow Plans Pricing
  plan_count: 9
  slug: zentriaflow-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 9
  name: Zentria Flow Rate Limits
  slug: zentriaflow-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Zentria Flow API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 4
  slug: zentriaflow-com-rules
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 64.5
    discoverability: 83.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Zentria Flow Authentication
  slug: zentriaflow-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Zentria Flow Domain Security
  slug: zentriaflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zentria Flow Vulnerability Disclosure
  slug: zentriaflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zentria Flow Trust Center
  slug: zentriaflow-com-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 1
skills:
- name: tariff-check
  slug: zentriaflow-com-tariff-check
  url: https://artifacts.apis.io/zentriaflow-com/skills/zentriaflow-com-tariff-check.md
slug: zentriaflow-com
tags:
- Company
- Import
- Tariffs
- Landed Cost
website: https://zentriaflow.com
---
