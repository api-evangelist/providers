---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: TravelKit Agentic Access
  operation_count: 86
  slug: travelkit-dev-agentic-access
  summary_line: 86 operations · 40 acting
api_count: 2
apis:
- description: Keyless remote MCP server over Streamable HTTP. The unified /mcp endpoint exposes read-only travel tools for catalog search, airports and routes, airline and ACRISS codes, EU261 and SHY-YOLCU passenge
  name: TravelKit Remote MCP
  slug: travelkit-remote-mcp
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'payments-vcc contract-shaped sandbox (v1) — POST /airwallex/api/v1/authentication/login (x-client-id: tk_awx_client, x-api-key: tk_awx_key) -> Authorization: Bearer <token>'
  name: TravelKit Airwallex Issuing API
  slug: travelkit-dev-airwallex-issuing-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'pms contract-shaped sandbox (v1) — POST /apaleo/connect/token (client_id=tk_apaleo_client, client_secret=tk_apaleo_secret) -> Authorization: Bearer <access_token>'
  name: TravelKit Apaleo PMS API
  slug: travelkit-dev-apaleo-pms-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'car-rental contract-shaped sandbox (v2) — POST /avis-budget/oauth/token/v2 (client_id=tk_abg_demo_client, client_secret=tk_abg_demo_secret) -> Authorization: Bearer <token> + client_id: tk_abg_demo_cl'
  name: TravelKit Avis Budget Group Cars API
  slug: travelkit-dev-avis-budget-group-cars-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'lodging-demand contract-shaped sandbox (v3.3 / v3.1) — Authorization: Bearer tk_bk_demo_token + X-Affiliate-Id: 123456'
  name: TravelKit Booking.com Demand API
  slug: travelkit-dev-booking-com-demand-api-api
- baseURL: https://travelkit.dev
  baseurl_source: declared
  description: The index of published records.
  name: TravelKit Catalog API
  slug: travelkit-dev-catalog-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'flights contract-shaped sandbox (v2) — Authorization: Bearer duffel_test_tk_demo + Duffel-Version: v2'
  name: TravelKit Duffel Air API
  slug: travelkit-dev-duffel-air-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'lodging contract-shaped sandbox (v3) — Authorization: EAN apikey=tk_demo_key,signature=SHA512(apiKey+secret+timestamp),timestamp=<UNIX_SEC> (secret: tk_demo_secret) + Customer-Ip on shopping/booking'
  name: TravelKit Expedia Group Rapid API
  slug: travelkit-dev-expedia-group-rapid-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'activities contract-shaped sandbox (v1) — X-Access-Token: tk_gyg_demo_token'
  name: TravelKit GetYourGuide Partner API
  slug: travelkit-dev-getyourguide-partner-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'bedbank contract-shaped sandbox (1.0) — Api-key: tk_hb_demo_key + X-Signature: SHA256(apiKey+secret+unixSec) (secret: tk_hb_demo_secret)'
  name: TravelKit Hotelbeds Hotel API
  slug: travelkit-dev-hotelbeds-hotel-api-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: Unauthenticated manifest, OpenAPI, health, and per-provider endpoint discovery
  name: TravelKit Platform Discovery API
  slug: travelkit-dev-platform-discovery-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: 'rail contract-shaped sandbox (era-v1) — POST /rail-europe/oauth20/token (client_id=tk_era_client, client_secret=tk_era_secret) -> Authorization: Bearer <token> + X-Point-Of-Sale: tk_pos_demo'
  name: TravelKit Rail Europe ERA API
  slug: travelkit-dev-rail-europe-era-api-api
- baseURL: https://travelkit.dev
  baseurl_source: declared
  description: One document per published record.
  name: TravelKit Records API
  slug: travelkit-dev-records-api
- baseURL: https://travelkit.dev
  baseurl_source: declared
  description: JSON Schemas and this description.
  name: TravelKit Schemas API
  slug: travelkit-dev-schemas-api
- baseURL: https://travelkit.dev/catalog/v1
  baseurl_source: declared
  description: Preview-only HMAC-SHA256 signed webhook generator
  name: TravelKit Webhooks API
  slug: travelkit-dev-webhooks-api
artifact_total: 39
collections:
- collection_type: postman
  name: TravelKit.dev — Catalog API v1 & 9 Travel Mock Sandboxes
  slug: postman-travelkit-dev-catalog-and-mocks
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://travelkit.dev/status
- group: agent
  href: https://artifacts.apis.io/travelkit-dev/agentic-access/travelkit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travelkit-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/travelkit-dev/rate-limits/travelkit-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travelkit-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travelkit-dev/plans/travelkit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travelkit-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/rules/travelkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/travelkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/json-ld/travelkit-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travelkit-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/travelkit-dev/vocabulary/travelkit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travelkit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/travelkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/data-model/travelkit-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travelkit-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/travelkit-dev/cli/travelkit-dev-cli.yml
  title: ''
  type: CLI
  url: cli/travelkit-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/conventions/travelkit-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/travelkit-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/conventions/travelkit-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/travelkit-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/travelkitdev/.github/blob/main/SECURITY.md
- group: operate
  title: ''
  type: Deprecation
  url: https://travelkit.dev/docs/catalog-json
- group: design
  href: https://artifacts.apis.io/travelkit-dev/lifecycle/travelkit-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/travelkit-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/errors/travelkit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/travelkit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/travelkit-dev/conformance/travelkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travelkit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/travelkit-dev/llms/travelkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelkit-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/travelkit-dev/mcp/travelkit-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/travelkit-dev-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/travelkit-dev/well-known/travelkit-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/travelkit-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/travelkit-dev/well-known/travelkit-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/travelkit-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/travelkit-dev/hosts/travelkit-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/travelkit-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/travelkit-dev/integrations/travelkit-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/travelkit-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/travelkit-dev/vendors/travelkit-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/travelkit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/travelkit-dev/packages/travelkit-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/travelkit-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/travelkit-dev/packages/travelkit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/travelkit-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/travelkit-dev/authentication/travelkit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travelkit-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://travelkit.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://travelkit.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://travelkit.dev/docs/catalog-api
- group: start
  title: ''
  type: GettingStarted
  url: https://travelkit.dev/start-here
- group: company
  title: ''
  type: Blog
  url: https://travelkit.dev/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://travelkit.dev/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/travelkitdev
- group: operate
  title: ''
  type: Support
  url: https://travelkit.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelkit.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelkit.dev/privacy
- group: build
  title: ''
  type: Postman
  url: https://travelkit.dev/postman/travelkit-catalog-and-mocks.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://travelkit.dev/privacy
- group: auth
  href: https://artifacts.apis.io/travelkit-dev/security/travelkit-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/travelkit-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/travelkit-dev/security/travelkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelkit-dev-domain-security.yml
- group: start
  href: https://artifacts.apis.io/travelkit-dev/sandbox/travelkit-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/travelkit-dev-sandbox.yml
created: '2026-12-24'
description: 'TravelKit (travelkit.dev) is a discovery, learning and integration hub for developers building AI agents for travel: a source-verified registry of travel MCP servers, agent skills, travel APIs and the providers behind them, published as HTML, Markdown twins, llms.txt and a static, keyless, versioned catalog JSON API described in OpenAPI 3.1. It also operates a keyless remote MCP server at mcp.travelkit.dev (unified read-only travel tools, modular endpoints such as the Airports & Routes MCP, and a stateful synthetic booking sandbox), independent contract-shaped mock sandboxes of popular travel APIs at mock.travelkit.dev, and MIT-licensed open-source MCP servers, skills and a mock CLI published to npm under @travelkit. TravelKit is not a travel agency and does not sell or book trips. It is operated by Bobintech Yazılım Sanayi Ticaret Limited Şirketi (Bobin Technology) in İstanbul, Türkiye.'
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: TravelKit agent template record
  property_count: 34
  slug: travelkit-dev-agent-record
- name: TravelKit travel API record
  property_count: 42
  slug: travelkit-dev-api-record
- name: AvisBudgetVehiclesResponse
  property_count: 3
  slug: travelkit-dev-avis-budget-vehicles-response
- name: BookingAccommodationsSearchRequest
  property_count: 7
  slug: travelkit-dev-booking-accommodations-search-request
- name: CatalogIndex
  property_count: 7
  slug: travelkit-dev-catalog-index
- name: DuffelOrderResponse
  property_count: 1
  slug: travelkit-dev-duffel-order-response
- name: ExpediaCreateItineraryRequest
  property_count: 6
  slug: travelkit-dev-expedia-create-itinerary-request
- name: TravelKit MCP server record
  property_count: 40
  slug: travelkit-dev-mcp-record
- name: PlatformIndex
  property_count: 12
  slug: travelkit-dev-platform-index
- name: ProviderEndpointsDoc
  property_count: 15
  slug: travelkit-dev-provider-endpoints-doc
- name: TravelKit provider record
  property_count: 28
  slug: travelkit-dev-provider-record
- name: TravelKit agent skill record
  property_count: 35
  slug: travelkit-dev-skill-record
jsonld:
- class_count: 82
  name: Travelkit Dev Context
  property_count: 289
  slug: travelkit-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.travelkit.dev over streamable HTTP; 38 tools listed.
  name: TravelKit Remote MCP
  slug: travelkit-remote-mcp
modified: '2026-12-24'
name: TravelKit
nav: Providers
network: true
overview: 'TravelKit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Airwallex Issuing API, Apaleo PMS API, Avis Budget Group Cars API, and 12 more. Tagged areas include Company, Travel, MCP, AI Agents, and Agent Skills.


  The TravelKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TravelKit''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 35 more developer resources.'
plans:
- name: TravelKit Plans Pricing
  plan_count: 1
  slug: travelkit-dev-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: TravelKit Rate Limits
  slug: travelkit-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TravelKit API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 12
  slug: travelkit-dev-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 76.2
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TravelKit Authentication
  slug: travelkit-dev-authentication
  summary_line: apiKey/http · 9 schemes
- kind: domain-security
  name: TravelKit Domain Security
  slug: travelkit-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TravelKit Vulnerability Disclosure
  slug: travelkit-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: travelkit-rehearse-hotel-booking
  slug: travelkit-dev-rehearse-hotel-booking
  url: https://artifacts.apis.io/travelkit-dev/skills/travelkit-dev-rehearse-hotel-booking.md
- name: travelkit-sync-catalog-records
  slug: travelkit-dev-sync-catalog-records
  url: https://artifacts.apis.io/travelkit-dev/skills/travelkit-dev-sync-catalog-records.md
slug: travelkit-dev
tags:
- Company
- Travel
- MCP
- AI Agents
- Agent Skills
- API Catalog
- Sandbox
- Airports
- Open Source
website: https://travelkit.dev/
---
