---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SpecCheck Agentic Access
  operation_count: 8
  slug: speccheck-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.speccheckrx.com
  baseurl_source: declared
  description: Obtain bearer access tokens.
  name: SpecCheck Authentication API
  slug: speccheck-authentication-api
- baseURL: https://api.speccheckrx.com
  baseurl_source: declared
  description: Lens styles, materials, and add-ons available for a lab.
  name: SpecCheck Catalogs API
  slug: speccheck-catalogs-api
- baseURL: https://api.speccheckrx.com
  baseurl_source: declared
  description: Labs associated with a user and their order settings.
  name: SpecCheck Labs API
  slug: speccheck-labs-api
- baseURL: https://api.speccheckrx.com
  baseurl_source: declared
  description: Create and list optical orders.
  name: SpecCheck Orders API
  slug: speccheck-orders-api
arazzos:
- description: 'End-to-end flow: authenticate with client credentials, resolve the user''s lab and its order settings, walk the lens catalog (styles → materials → add-ons), then submit a prescription order. Every oper'
  name: SpecCheck — Create a prescription (rx) order
  slug: speccheck-create-rx-order
- description: Authenticate, resolve the user's lab, then page recent orders (most recent first) with cursor pagination and an optional created-date filter. Every operationId is verified against openapi/speccheck-op
  name: SpecCheck — List recent orders for a lab
  slug: speccheck-list-recent-orders
artifact_total: 16
collections:
- collection_type: open
  name: SpecCheck Authentication API
  slug: open-speccheck-authentication-api
- collection_type: open
  name: SpecCheck Authentication Catalogs API
  slug: open-speccheck-catalogs-api
- collection_type: open
  name: SpecCheck Authentication Labs API
  slug: open-speccheck-labs-api
- collection_type: open
  name: SpecCheck Authentication Orders API
  slug: open-speccheck-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.speccheckrx.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.speccheckrx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.speccheckrx.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.speccheckrx.com/api-reference/endpoint/create_order
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.speccheckrx.com/introduction
- group: start
  title: ''
  type: Login
  url: https://dashboard.speccheckrx.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.speccheckrx.com/
- group: docs
  href: https://artifacts.apis.io/speccheck/openapi/_original/speccheck-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/speccheck-openapi.yml
- group: auth
  href: https://artifacts.apis.io/speccheck/authentication/speccheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speccheck-authentication.yml
- group: design
  href: https://artifacts.apis.io/speccheck/conventions/speccheck-conventions.yml
  title: ''
  type: Conventions
  url: conventions/speccheck-conventions.yml
- group: design
  href: https://artifacts.apis.io/speccheck/conventions/speccheck-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/speccheck-conventions.yml
- group: design
  href: https://artifacts.apis.io/speccheck/errors/speccheck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/speccheck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/speccheck/lifecycle/speccheck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speccheck-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/speccheck/sandbox/speccheck-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/speccheck-sandbox.yml
- group: design
  href: https://artifacts.apis.io/speccheck/data-model/speccheck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/speccheck-data-model.yml
- group: design
  href: https://artifacts.apis.io/speccheck/conformance/speccheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speccheck-conformance.yml
- group: agent
  href: https://artifacts.apis.io/speccheck/mcp/speccheck-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/speccheck-mcp.yml
- group: agent
  href: https://artifacts.apis.io/speccheck/llms/speccheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speccheck-llms.txt
- group: other
  href: https://artifacts.apis.io/speccheck/overlays/speccheck-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/speccheck-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/speccheck/well-known/speccheck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speccheck-well-known.yml
- group: agent
  href: https://artifacts.apis.io/speccheck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/speccheck/agentic-access/speccheck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speccheck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/speccheck/security/speccheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speccheck-domain-security.yml
- group: design
  href: https://artifacts.apis.io/speccheck/arazzo/speccheck-create-rx-order.yml
  title: Create a prescription (rx) order
  type: Arazzo
  url: arazzo/speccheck-create-rx-order.yml
- group: design
  href: https://artifacts.apis.io/speccheck/arazzo/speccheck-list-recent-orders.yml
  title: List recent orders for a lab
  type: Arazzo
  url: arazzo/speccheck-list-recent-orders.yml
- group: company
  title: ''
  type: Website
  url: https://speccheckrx.com/
created: '2026-07-17'
description: SpecCheck (speccheckrx.com) is an optical lab ordering platform for eyecare practices and eyewear partners. Its REST API lets integrators authenticate with client credentials, list the labs a user is associated with, retrieve a lab's order settings, browse the lens catalog (styles, materials, and add-on coats, colors, and tints), and create prescription (rx), frame, redo, and multi-pair orders. The API uses 24-hour bearer tokens plus a User-Email actor header, an Idempotency-Key header for safe POST retries, cursor pagination on list endpoints, and a consistent error envelope. SpecCheck was surfaced as a portfolio company of Initialized Capital and enriched by the API Evangelist pipeline from its public documentation at docs.speccheckrx.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speccheck.png
layout: provider
modified: '2026-10-06'
name: SpecCheck
nav: Providers
network: true
overview: 'SpecCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Catalogs API, Labs API, and 1 more. Tagged areas include Company, Enterprise Saas, Optical, Eyewear, and Eye Care.


  The SpecCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  SpecCheck''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, sandbox, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: SpecCheck API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: speccheck-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.88
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/speccheck/speccheck-2026-09-02T160346.png
security:
- kind: authentication
  name: SpecCheck Authentication
  slug: speccheck-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SpecCheck Domain Security
  slug: speccheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a prescription (rx) order with SpecCheck
  slug: speccheck-create-rx-order
  url: https://artifacts.apis.io/speccheck/skills/speccheck-create-rx-order.md
- name: List and page through SpecCheck orders
  slug: speccheck-list-orders
  url: https://artifacts.apis.io/speccheck/skills/speccheck-list-orders.md
slug: speccheck
tags:
- Company
- Enterprise Saas
- Optical
- Eyewear
- Eye Care
- Optical Labs
- Prescriptions
- Ordering
- Healthcare
website: https://speccheckrx.com/
---
