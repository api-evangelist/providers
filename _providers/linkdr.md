---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LinkDR MCP Agentic Access
  operation_count: 9
  slug: linkdr-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://linkdr.com
  baseurl_source: declared
  description: 'Operator tools for LinkDR admins: orders, projects, publisher outreach, and customer emails.'
  name: LinkDR MCP Admin MCP API
  slug: linkdr-admin-mcp-api
- baseURL: https://linkdr.com
  baseurl_source: declared
  description: Managed-backlink skill, llms.txt index, and per-page markdown negotiation.
  name: LinkDR MCP Agent resources API
  slug: linkdr-agent-resources-api
- baseURL: https://linkdr.com
  baseurl_source: declared
  description: Your projects, orders, and links, plus cache-first research, behind OAuth 2.1 (any LinkDR account).
  name: LinkDR MCP MCP API
  slug: linkdr-mcp-api
- baseURL: https://linkdr.com
  baseurl_source: declared
  description: Read-only endpoints that work without an account, subject to rate limits.
  name: LinkDR MCP Public data API
  slug: linkdr-public-data-api
- baseURL: https://linkdr.com
  baseurl_source: declared
  description: Health and machine-readable metadata.
  name: LinkDR MCP System API
  slug: linkdr-system-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/linkdr/capabilities/linkdr-capability-edges.yml
  title: LinkDR MCP Business Capability Map
  type: CapabilityMap
  url: capabilities/linkdr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linkdr/agentic-access/linkdr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkdr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkdr/plans/linkdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkdr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkdr/rules/linkdr-rules.yml
  title: ''
  type: Spectral
  url: rules/linkdr-rules.yml
- group: design
  href: https://artifacts.apis.io/linkdr/json-ld/linkdr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkdr-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkdr/vocabulary/linkdr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkdr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linkdr/data-model/linkdr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkdr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/linkdr/authentication/linkdr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkdr-authentication.yml
- group: design
  href: https://artifacts.apis.io/linkdr/errors/linkdr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkdr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkdr/conformance/linkdr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkdr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkdr/llms/linkdr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkdr-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkdr/well-known/linkdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkdr/hosts/linkdr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkdr-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkdr/vendors/linkdr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkdr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkdr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkdr.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://linkdr.com/keyword/news
- group: docs
  title: ''
  type: APIReference
  url: https://linkdr.com/docs
- group: auth
  href: https://artifacts.apis.io/linkdr/scopes/linkdr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linkdr-scopes.yml
- group: auth
  href: https://artifacts.apis.io/linkdr/security/linkdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkdr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkdr.com
- group: docs
  title: ''
  type: Documentation
  url: https://linkdr.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://linkdr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://linkdr.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://linkdr.com/onboarding
- group: operate
  title: ''
  type: Support
  url: https://linkdr.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://linkdr.com/login
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.linkdr.com/openapi.json
  - status: null
    url: https://linkdr.com/openapi.json
  - status: 401
    url: https://linkdr.com/mcp
  - status: 200
    url: https://linkdr.com
  reason: partner-login
  state: gated
created: '2026-11-08'
description: LinkDR MCP provides a managed backlink building service focused on improving Google and AI search visibility for SaaS and AI brands. It offers AI‑enhanced outreach, editorial placements, and a 60‑day money‑back guarantee, with pricing starting at $160 per link. The platform includes tools for ranking analysis, competitor backlink checking, and automated content creation to help clients outrank competitors in both traditional search and AI‑driven results.
image: https://linkdr.com/images/og/homepage.jpg
json_schemas:
- name: DomainQuickInfo
  property_count: 5
  slug: linkdr-domain-quick-info
- name: HealthStatus
  property_count: 1
  slug: linkdr-health-status
- name: JsonRpcResponse
  property_count: 4
  slug: linkdr-json-rpc-response
jsonld:
- class_count: 4
  name: Linkdr Context
  property_count: 10
  slug: linkdr-context
layout: provider
modified: '2026-11-08'
name: LinkDR MCP
nav: Providers
network: true
overview: 'LinkDR MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Admin MCP API, Agent resources API, MCP API, and 2 more. Tagged areas include Company, SEO, Backlink, Artificial Intelligence, and Software-as-a-Service.


  The LinkDR MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LinkDR MCP''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, getting-started guide, support, and 20 more developer resources.'
plans:
- name: LinkDR MCP Plans Pricing
  plan_count: 8
  slug: linkdr-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LinkDR MCP API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: linkdr-rules
scopes:
- name: LinkDR MCP Scopes
  scope_count: 4
  slug: linkdr-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.95
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LinkDR MCP Authentication
  slug: linkdr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LinkDR MCP Domain Security
  slug: linkdr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkdr
tags:
- Company
- SEO
- Backlink
- Artificial Intelligence
- Software-as-a-Service
website: https://linkdr.com
---
