---
access_model:
  confidence: high
  label: Enterprise · Contact sales for credentials
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - https://api.basis.net/swagger.json
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Basis Agentic Access
  operation_count: 31
  slug: basis-agentic-access
  summary_line: 31 operations
api_count: 1
apis:
- baseURL: https://api.basis.net
  baseurl_source: declared
  description: The Analytics API from Basis — 31 operation(s) for analytics.
  name: Basis Analytics API
  phrasing_intents:
  - id: getV1Me
    intent: Get the authenticated user
    question: Which user am I authenticated as?
  - id: getV1Agency
    intent: Get the agency details
    question: What details are stored for my agency?
  - id: getV1BrandsById
    intent: Get a brand
    question: How do I look up one brand by its ID?
  - id: getV1Brands
    intent: List brands
    question: Which brands does my agency manage?
  - id: getV1ClientsById
    intent: Get a client
    question: How do I look up one client by its ID?
  - id: getV1Clients
    intent: List clients
    question: Which clients does my agency represent?
  - id: getV1VendorsById
    intent: Get a vendor
    question: How do I look up one vendor by its ID?
  - id: getV1Vendors
    intent: List vendors
    question: Which vendors sell products or services for payment?
  phrasing_ops: 31
  slug: basis-analytics-api
artifact_total: 31
collections:
- collection_type: open
  name: Basis Platform Analytics API
  slug: open-basis-analytics-api
common:
- group: agent
  href: https://artifacts.apis.io/basis/agentic-access/basis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/basis/security/basis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/basis/authentication/basis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basis-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://basis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://basis.com/technology/enterprise-api
- group: company
  title: ''
  type: Blog
  url: https://basis.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://basis.com/technology/enterprise-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/basis-technologies
- group: other
  title: ''
  type: X
  url: https://twitter.com/basisglobaltech
- group: commercial
  href: https://artifacts.apis.io/basis/plans/basis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/basis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/basis/rate-limits/basis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/basis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/basis/finops/basis-finops.yml
  title: ''
  type: FinOps
  url: finops/basis-finops.yml
- group: auth
  href: https://artifacts.apis.io/basis/scopes/basis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/basis-scopes.yml
- group: design
  href: https://artifacts.apis.io/basis/conventions/basis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/basis-conventions.yml
- group: design
  href: https://artifacts.apis.io/basis/errors/basis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/basis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/basis/lifecycle/basis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/basis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/basis/conformance/basis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/basis/conformance/basis-conformance.yml
  title: EU-U.S. Data Privacy Framework, IAB member, DAA AdChoices participant
  type: Compliance
  url: conformance/basis-conformance.yml
- group: design
  href: https://artifacts.apis.io/basis/data-model/basis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/basis-data-model.yml
- group: start
  href: https://artifacts.apis.io/basis/sandbox/basis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/basis-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/basis/well-known/basis-well-known.yml
  title: OIDC discovery + RFC 8414 metadata served at auth.basis.net
  type: WellKnown
  url: well-known/basis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/basis/mcp/basis-mcp.yml
  title: Candidate tool surface derived from the Basis OpenAPI — Basis operates no MCP server
  type: X-MCPServerCandidate
  url: mcp/basis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/basis/llms/basis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/basis-llms.txt
- group: agent
  href: https://artifacts.apis.io/basis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/basis/packages/basis-packages.yml
  title: No first-party SDK published in any registry
  type: Packages
  url: packages/basis-packages.yml
- group: design
  href: https://artifacts.apis.io/basis/vocabulary/basis-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/basis-vocabulary.json
- group: start
  title: ''
  type: SignUp
  url: https://platform.basis.net/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.basis.com/
- group: operate
  title: ''
  type: Support
  url: https://basis.com/connect
- group: other
  href: https://artifacts.apis.io/basis/privacy/basis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basis-privacy-policy.yml
created: '2026-06-13'
description: Basis is an advertising automation platform providing REST APIs for programmatic DSP campaign management, audience targeting, publisher management, reporting, and omnichannel media buying automation across display, video, audio, native, connected TV, and site-direct channels.
examples:
- key_count: 1
  name: Basis Api Examples
  slug: basis-api-examples
finops:
- has_sources: true
  method: derived
  name: Basis Finops
  primary_unit: ''
  service_category: ''
  slug: basis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/basis.png
json_schemas:
- name: Agency Get
  property_count: 1
  slug: agency-get
- name: Brands Get
  property_count: 2
  slug: brands-get
- name: Campaigns Addons Get
  property_count: 2
  slug: campaigns-addons-get
- name: Campaigns Get
  property_count: 3
  slug: campaigns-get
- name: Campaigns Line_Items Get
  property_count: 3
  slug: campaigns-line_items-get
- name: Clients Get
  property_count: 2
  slug: clients-get
- name: Conversions Get
  property_count: 2
  slug: conversions-get
- name: Creatives Get
  property_count: 2
  slug: creatives-get
- name: Delivery_Sources Get
  property_count: 2
  slug: delivery_sources-get
- name: Groups Get
  property_count: 2
  slug: groups-get
- name: Kpis Get
  property_count: 2
  slug: kpis-get
- name: Me Get
  property_count: 1
  slug: me-get
- name: Properties Get
  property_count: 3
  slug: properties-get
- name: Stats Get
  property_count: 2
  slug: stats-get
- name: Tactics Get
  property_count: 2
  slug: tactics-get
- name: Vendors Get
  property_count: 2
  slug: vendors-get
- name: Verticals Get
  property_count: 2
  slug: verticals-get
jsonld:
- class_count: 18
  name: Basis Context
  property_count: 9
  slug: basis-context
layout: provider
modified: '2026-08-13'
name: Basis
nav: Providers
network: true
overview: 'Basis publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Analytics API. Tagged areas include Programmatic Advertising, DSP, Media Buying, Campaign Management, and Audience Targeting.


  The Basis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Basis'' developer surface includes authentication, documentation, engineering blog, pricing, sandbox, signup flow, support, and 23 more developer resources.'
plans:
- name: Basis Plans Pricing
  plan_count: 1
  slug: basis-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Basis Rate Limits
  slug: basis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Basis — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: basis-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 78.2
    catalog_earned_first_party: 20.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 41.7
    contract_quality: 71.4
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/basis/basis-2026-06-20T173036.png
security:
- kind: authentication
  name: Basis Authentication
  slug: basis-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Basis Domain Security
  slug: basis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate against the Basis Platform API and make a first read
  slug: basis-authenticate-and-read
  url: https://artifacts.apis.io/basis/skills/basis-authenticate-and-read.md
- name: Build a campaign delivery and performance report from Basis
  slug: basis-campaign-delivery-report
  url: https://artifacts.apis.io/basis/skills/basis-campaign-delivery-report.md
- name: Sync the Basis account hierarchy and reference taxonomy
  slug: basis-sync-account-hierarchy
  url: https://artifacts.apis.io/basis/skills/basis-sync-account-hierarchy.md
slug: basis
tags:
- Programmatic Advertising
- DSP
- Media Buying
- Campaign Management
- Audience Targeting
- AdTech
website: https://basis.com/
---
