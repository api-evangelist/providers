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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Shapesoda Agentic Access
  operation_count: 7
  slug: shapesoda-com-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://shapesoda.com
  baseurl_source: declared
  description: Credits and usage of the account that owns the key.
  name: Shapesoda Account API
  slug: shapesoda-com-account-api
- baseURL: https://shapesoda.com
  baseurl_source: declared
  description: Model Context Protocol server for AI agents and the short-lived upload links it hands out.
  name: Shapesoda MCP API
  slug: shapesoda-com-mcp-api
- baseURL: https://shapesoda.com
  baseurl_source: declared
  description: Public price list.
  name: Shapesoda Plans API
  slug: shapesoda-com-plans-api
- baseURL: https://shapesoda.com
  baseurl_source: declared
  description: 'Stored results (24 hours, up to 30 days with `retention_days`): download in any format, upgrade a preview, delete.'
  name: Shapesoda Results API
  slug: shapesoda-com-results-api
- baseURL: https://shapesoda.com
  baseurl_source: declared
  description: Raster to vector conversion.
  name: Shapesoda Vectorize API
  slug: shapesoda-com-vectorize-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/shapesoda-com/capabilities/shapesoda-com-capability-edges.yml
  title: Shapesoda Business Capability Map
  type: CapabilityMap
  url: capabilities/shapesoda-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://shapesoda.com/guides
- group: agent
  href: https://artifacts.apis.io/shapesoda-com/agentic-access/shapesoda-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shapesoda-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shapesoda-com/plans/shapesoda-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shapesoda-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shapesoda-com/rules/shapesoda-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shapesoda-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shapesoda-com/json-ld/shapesoda-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shapesoda-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shapesoda-com/vocabulary/shapesoda-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shapesoda-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shapesoda-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shapesoda-com/data-model/shapesoda-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shapesoda-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shapesoda-com/errors/shapesoda-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shapesoda-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shapesoda-com/conformance/shapesoda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shapesoda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shapesoda-com/llms/shapesoda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shapesoda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shapesoda-com/well-known/shapesoda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shapesoda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shapesoda-com/hosts/shapesoda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shapesoda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shapesoda-com/vendors/shapesoda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shapesoda-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shapesoda.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@shapesoda/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shapesoda.com/privacy
- group: auth
  href: https://artifacts.apis.io/shapesoda-com/authentication/shapesoda-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shapesoda-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shapesoda-com/security/shapesoda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shapesoda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shapesoda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://shapesoda.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://shapesoda.com/pricing
created: '2026-11-24'
description: Shapesoda provides an online service that converts raster images such as PNG, JPG, or WebP into clean vector graphics like SVG, PDF, EPS, or DXF. Users can download the results, edit them in the browser, or integrate the conversion capability via the Shapesoda API. The platform offers a free trial, tiered pricing plans, and documentation for developers to automate image vectorization in seconds.
image: https://shapesoda.com/og.png
json_schemas:
- name: AccountResponse
  property_count: 2
  slug: shapesoda-com-account-response
- name: Colors
  property_count: 0
  slug: shapesoda-com-colors
- name: FormatList
  property_count: 0
  slug: shapesoda-com-format-list
- name: JsonRpcRequest
  property_count: 4
  slug: shapesoda-com-json-rpc-request
- name: Plans
  property_count: 9
  slug: shapesoda-com-plans
- name: VectorizeJson
  property_count: 11
  slug: shapesoda-com-vectorize-json
jsonld:
- class_count: 24
  name: Shapesoda Com Context
  property_count: 38
  slug: shapesoda-com-context
layout: provider
modified: '2026-11-24'
name: Shapesoda
nav: Providers
network: true
overview: 'Shapesoda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, MCP API, Plans API, and 2 more. Tagged areas include Company, Image Conversion, Vector Graphics, and Software-as-a-Service.


  The Shapesoda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shapesoda''s developer surface includes documentation, authentication, API reference, pricing, and 19 more developer resources.'
plans:
- name: Shapesoda Plans Pricing
  plan_count: 3
  slug: shapesoda-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Shapesoda API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 2
  slug: shapesoda-com-rules
score:
  band: developing
  composite: 46.6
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
    base: 46.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 73.3
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Shapesoda Authentication
  slug: shapesoda-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Shapesoda Domain Security
  slug: shapesoda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shapesoda-com-mcp-upload
  slug: shapesoda-com-mcp-upload
  url: https://artifacts.apis.io/shapesoda-com/skills/shapesoda-com-mcp-upload.md
slug: shapesoda-com
tags:
- Company
- Image Conversion
- Vector Graphics
- Software-as-a-Service
website: https://shapesoda.com/
---
