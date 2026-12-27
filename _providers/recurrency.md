---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.recurrency.com
  baseurl_source: declared
  conformant_ops: 1
  description: Supplier product catalog retrieval, filtering and upload.
  name: Recurrency E-Procurement API
  slug: recurrency-e-procurement-api
- baseURL: https://api.recurrency.com
  baseurl_source: declared
  description: Create, list and retrieve sales orders and quotes.
  name: Recurrency Orders API
  slug: recurrency-orders-api
arazzos:
- description: Discover a supplier, find an item, confirm price, create an order, and read it back.
  name: Recurrency procure-to-pay
  slug: recurrency-procure-to-pay
artifact_total: 13
collections:
- collection_type: open
  name: Recurrency E-Procurement API
  slug: open-recurrency-e-procurement-api
- collection_type: open
  name: Recurrency E-Procurement Orders API
  slug: open-recurrency-orders-api
common:
- group: other
  href: https://artifacts.apis.io/recurrency/overlays/recurrency-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/recurrency-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://recurrency.gitbook.io/recurrency/
- group: docs
  title: ''
  type: Documentation
  url: https://recurrency.gitbook.io/recurrency/
- group: auth
  href: https://artifacts.apis.io/recurrency/authentication/recurrency-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recurrency-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recurrency/scopes/recurrency-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recurrency-scopes.yml
- group: agent
  href: https://artifacts.apis.io/recurrency/mcp/recurrency-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recurrency-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recurrency/llms/recurrency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recurrency-llms.txt
- group: agent
  href: https://artifacts.apis.io/recurrency/well-known/recurrency-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recurrency-well-known.yml
- group: auth
  href: https://artifacts.apis.io/recurrency/well-known/recurrency-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recurrency-security.txt
- group: design
  href: https://artifacts.apis.io/recurrency/conformance/recurrency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recurrency-conformance.yml
- group: design
  href: https://artifacts.apis.io/recurrency/errors/recurrency-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recurrency-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recurrency/lifecycle/recurrency-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recurrency-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recurrency/conventions/recurrency-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recurrency-conventions.yml
- group: start
  href: https://artifacts.apis.io/recurrency/sandbox/recurrency-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/recurrency-sandbox.yml
- group: design
  href: https://artifacts.apis.io/recurrency/data-model/recurrency-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recurrency-data-model.yml
- group: agent
  href: https://artifacts.apis.io/recurrency/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recurrency/arazzo/recurrency-procure-to-pay.yml
  title: Recurrency procure-to-pay
  type: Arazzo
  url: arazzo/recurrency-procure-to-pay.yml
- group: auth
  href: https://artifacts.apis.io/recurrency/security/recurrency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recurrency-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/recurrency/security/recurrency-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recurrency-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recurrency/security/recurrency-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/recurrency-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.recurrency.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recurrency
- group: operate
  title: ''
  type: Support
  url: https://recurrency.gitbook.io/recurrency/support/need-help
- group: start
  title: ''
  type: SignUp
  url: https://www.recurrency.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recurrency.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recurrency.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.recurrency.com/
- group: commercial
  href: https://artifacts.apis.io/recurrency/terms/recurrency-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recurrency-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recurrency/privacy/recurrency-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recurrency-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recurrency/eligibility/recurrency-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recurrency-eligibility.yml
created: '2026-07-17'
description: Recurrency is an AI-powered ERP automation platform for wholesale distributors and B2B suppliers, sitting on top of distribution ERPs to automate and optimize purchasing and sales — forecasting, pricing, reorders and product recommendations across sales, purchasing and operations workflows. Recurrency exposes a public e-procurement REST API (documented on GitBook) for authenticating, retrieving and filtering a supplier's product catalog (items, availability, pricing, locations, groups), uploading catalog data, and creating and managing sales orders and quotes. It also operates a hosted, OAuth-secured MCP server for agent access. Backed by Bessemer Venture Partners.
image: https://storage.googleapis.com/s.mkswft.com/RmlsZTpiNjE4NGRjYy01OGVjLTQ2YWQtOWMyMS0zNjJiZWZiNmYxOTM=/recurrency-dashboard.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.recurrency.com over HTTP.
  name: Recurrency MCP Server
  slug: recurrency
modified: '2026-07-21'
name: Recurrency
nav: Providers
network: true
overview: 'Recurrency publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: E-Procurement API and Orders API. Tagged areas include Company, Artificial Intelligence, ERP, Distribution, and Wholesale.


  The Recurrency catalog on APIs.io includes 1 Spectral governance ruleset.


  Recurrency''s developer surface includes documentation, authentication, sandbox, engineering blog, support, signup flow, and 24 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Recurrency API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: recurrency-rules
scopes:
- name: Recurrency Scopes
  scope_count: 4
  slug: recurrency-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 17.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recurrency/recurrency-2026-08-17T081457.png
security:
- kind: authentication
  name: Recurrency Authentication
  slug: recurrency-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Recurrency Domain Security
  slug: recurrency-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Recurrency Vulnerability Disclosure
  slug: recurrency-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Recurrency procure-to-pay
  slug: recurrency-procure-to-pay
  url: https://artifacts.apis.io/recurrency/skills/recurrency-procure-to-pay.md
- name: Recurrency upload supplier catalog
  slug: recurrency-upload-catalog
  url: https://artifacts.apis.io/recurrency/skills/recurrency-upload-catalog.md
slug: recurrency
tags:
- Company
- Artificial Intelligence
- ERP
- Distribution
- Wholesale
- eProcurement
- Supply Chain
- Order
website: https://www.recurrency.com/
---
