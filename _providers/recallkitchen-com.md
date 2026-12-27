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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Recall Kitchen Agentic Access
  operation_count: 4
  slug: recallkitchen-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.recallkitchen.com
  baseurl_source: declared
  description: Model Context Protocol tools over streamable-http
  name: Recall Kitchen MCP API
  slug: recallkitchen-com-mcp-api
- baseURL: https://app.recallkitchen.com
  baseurl_source: declared
  description: Public recall notices
  name: Recall Kitchen Recalls API
  slug: recallkitchen-com-recalls-api
- baseURL: https://app.recallkitchen.com
  baseurl_source: declared
  description: Session product-image scan stream
  name: Recall Kitchen Scan API
  slug: recallkitchen-com-scan-api
- baseURL: https://app.recallkitchen.com
  baseurl_source: declared
  description: HTTP recall search
  name: Recall Kitchen Search API
  slug: recallkitchen-com-search-api
artifact_total: 17
asyncapis:
- description: ''
  name: Recallkitchen Com Webhooks
  slug: recallkitchen-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recallkitchen-com/capabilities/recallkitchen-com-capability-edges.yml
  title: Recall Kitchen Business Capability Map
  type: CapabilityMap
  url: capabilities/recallkitchen-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recallkitchen-com/agentic-access/recallkitchen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recallkitchen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/recallkitchen-com/plans/recallkitchen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recallkitchen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/rules/recallkitchen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recallkitchen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/json-ld/recallkitchen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recallkitchen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/vocabulary/recallkitchen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recallkitchen-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/asyncapi/recallkitchen-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recallkitchen-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/data-model/recallkitchen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recallkitchen-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/errors/recallkitchen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recallkitchen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recallkitchen-com/conformance/recallkitchen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recallkitchen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recallkitchen-com/llms/recallkitchen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recallkitchen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recallkitchen-com/well-known/recallkitchen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recallkitchen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recallkitchen-com/hosts/recallkitchen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recallkitchen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recallkitchen-com/vendors/recallkitchen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recallkitchen-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/recallkitchen-com/packages/recallkitchen-com-packages.yml
  title: ''
  type: SDKs
  url: packages/recallkitchen-com-packages.yml
- group: build
  href: https://artifacts.apis.io/recallkitchen-com/packages/recallkitchen-com-packages.yml
  title: ''
  type: Packages
  url: packages/recallkitchen-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.recallkitchen.com/api/login
- group: auth
  href: https://artifacts.apis.io/recallkitchen-com/authentication/recallkitchen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recallkitchen-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recallkitchen-com/security/recallkitchen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recallkitchen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recallkitchen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recallkitchen.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://recallkitchen.com/support.html
- group: company
  title: ''
  type: Blog
  url: https://recallkitchen.com/blog/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recallkitchen.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recallkitchen.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://recallkitchen.com/pricing.html
created: '2026-11-22'
description: Recall Kitchen is an Iowa‑based company that aggregates U.S. product recall alerts from government agencies such as the FDA, USDA, CPSC, and NHTSA. Users can create watchlists, receive free email alerts, and search recalls by product name, lot code, or UPC. The service is free, with optional paid plans for advanced features, and aims to help consumers, restaurants, and retailers stay informed about safety notices.
image: https://recallkitchen.com/images/shelf3-boxes.png
json_schemas:
- name: MCPJSONRPCRequest
  property_count: 4
  slug: recallkitchen-com-mcpjsonrpcrequest
- name: MCPJSONRPCResponse
  property_count: 4
  slug: recallkitchen-com-mcpjsonrpcresponse
- name: PublicRecallResponse
  property_count: 2
  slug: recallkitchen-com-public-recall-response
- name: ScanEvent
  property_count: 7
  slug: recallkitchen-com-scan-event
- name: ScanStreamRequest
  property_count: 3
  slug: recallkitchen-com-scan-stream-request
- name: SearchSourcesResponse
  property_count: 1
  slug: recallkitchen-com-search-sources-response
jsonld:
- class_count: 26
  name: Recallkitchen Com Context
  property_count: 59
  slug: recallkitchen-com-context
layout: provider
modified: '2026-11-22'
name: Recall Kitchen
nav: Providers
network: true
overview: 'Recall Kitchen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MCP API, Recalls API, Scan API, and 1 more. Tagged areas include Company, Recall, Alerts, and Food Safety.


  The Recall Kitchen catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recall Kitchen''s developer surface includes authentication, documentation, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Recall Kitchen Plans Pricing
  plan_count: 2
  slug: recallkitchen-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Recall Kitchen API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: recallkitchen-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recall Kitchen Authentication
  slug: recallkitchen-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Recall Kitchen Domain Security
  slug: recallkitchen-com-domain-security
  summary_line: TLSv1.3
slug: recallkitchen-com
tags:
- Company
- Recall
- Alerts
- Food Safety
website: https://recallkitchen.com/
---
