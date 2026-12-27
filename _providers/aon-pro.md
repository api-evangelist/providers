---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP API Query offers from user intent with Offer Query, read known Offer details with OfferInfo, or look up Offer cards you were served with the Offer Instance API; both use a Live API Key. Use Locat
  name: AON API
  slug: aon-api
- baseURL: https://api.aon.pro
  baseurl_source: declared
  description: 'AON API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AON API
  slug: aon-pro-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/aon-pro/capabilities/aon-pro-capability-edges.yml
  title: AON Business Capability Map
  type: CapabilityMap
  url: capabilities/aon-pro-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/aon-pro/rate-limits/aon-pro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aon-pro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aon-pro/rules/aon-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/aon-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/aon-pro/json-ld/aon-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aon-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/aon-pro/vocabulary/aon-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aon-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aon-pro/data-model/aon-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aon-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/aon-pro/components/aon-pro-components.yml
  title: ''
  type: Components
  url: components/aon-pro-components.yml
- group: build
  href: https://artifacts.apis.io/aon-pro/cli/aon-pro-cli.yml
  title: ''
  type: CLI
  url: cli/aon-pro-cli.yml
- group: operate
  href: https://artifacts.apis.io/aon-pro/changelog/aon-pro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aon-pro-changelog.yml
- group: start
  href: https://artifacts.apis.io/aon-pro/sandbox/aon-pro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aon-pro-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/aon-pro/authentication/aon-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aon-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/aon-pro/conformance/aon-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aon-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aon-pro/llms/aon-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aon-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/aon-pro/mcp/aon-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aon-pro-mcp.yml
- group: other
  href: https://artifacts.apis.io/aon-pro/hosts/aon-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aon-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/aon-pro/vendors/aon-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aon-pro-vendors.yml
- group: build
  href: https://artifacts.apis.io/aon-pro/packages/aon-pro-packages.yml
  title: ''
  type: SDKs
  url: packages/aon-pro-packages.yml
- group: build
  href: https://artifacts.apis.io/aon-pro/packages/aon-pro-packages.yml
  title: ''
  type: Packages
  url: packages/aon-pro-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aon.pro/changelog
- group: auth
  href: https://artifacts.apis.io/aon-pro/security/aon-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aon-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aon.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aon.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aon.pro/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aon.pro/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aon.pro/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.aon.pro/faq
- group: start
  title: ''
  type: SignUp
  url: https://auth.aon.pro/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aon.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aon.pro/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentoffernetwork
- group: commercial
  href: https://artifacts.apis.io/aon-pro/terms/aon-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aon-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aon-pro/privacy/aon-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aon-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aon-pro/eligibility/aon-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aon-pro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aon-pro/data-license/aon-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aon-pro-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Docs provide a Base URL but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.aon.pro/api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AON – Agent Offer Network for AI‑Native Commerce provides a structured offer layer that connects AI product builders with merchant offers. It enables AI agents to monetize user intent through real‑time offer discovery, attribution, and outcome‑based commission models. Publishers can integrate via REST, SDKs, or MCP, gaining control over presentation while preserving revenue tracking. The platform supports various verticals such as travel, retail, and gaming, offering customizable UI components and detailed reporting. AON is a product of VertexFlow, aiming to simplify monetization for autonomous AI applications.
image: https://www.aon.pro/aon-logo-wordmark.png
json_schemas:
- name: GetV1PostbackPartneridResponse
  property_count: 9
  slug: aon-pro-get-v1-postback-partnerid-response
- name: GetV1PublicPlacementsPlacementidSetupResponse
  property_count: 6
  slug: aon-pro-get-v1-public-placements-placementid-setup-response
- name: PostV1DeveloperReportsOffersBatchRequest
  property_count: 3
  slug: aon-pro-post-v1-developer-reports-offers-batch-request
- name: PostV1DeveloperReportsOffersBatchResponse
  property_count: 13
  slug: aon-pro-post-v1-developer-reports-offers-batch-response
- name: PostV1OffersQueryRequest
  property_count: 6
  slug: aon-pro-post-v1-offers-query-request
- name: PostV2DeveloperReportsOffersBatchResponse
  property_count: 4
  slug: aon-pro-post-v2-developer-reports-offers-batch-response
jsonld:
- class_count: 15
  name: Aon Pro Context
  property_count: 47
  slug: aon-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.aon.pro.
  name: AON MCP Server
  slug: aon-pro-mcp-yml
modified: '2026-11-01'
name: AON
nav: Providers
network: true
overview: 'AON is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, Monetization, Offer Network, and Platform.


  The AON catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AON''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: AON Plans Pricing
  plan_count: 0
  slug: aon-pro-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: AON Rate Limits
  slug: aon-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AON API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 2
  slug: aon-pro-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 43.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.74
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 28.0
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aon-pro/aon-pro-2026-12-08T192350.png
security:
- kind: authentication
  name: AON Authentication
  slug: aon-pro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AON Domain Security
  slug: aon-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aon-pro
tags:
- Artificial Intelligence
- Commerce
- Monetization
- Offer Network
- Platform
website: https://aon.pro/
---
