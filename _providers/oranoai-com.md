---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP (Managed Content Platform) provides API access to video summarization and content transformation tools. Documentation is at the MCP reference page.
  name: ORANO MCP
  slug: orano-mcp
- description: 'ORANO API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: ORANO API
  slug: oranoai-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/oranoai-com/capabilities/oranoai-com-capability-edges.yml
  title: ORANO Business Capability Map
  type: CapabilityMap
  url: capabilities/oranoai-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/oranoai-com/plans/oranoai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oranoai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oranoai-com/rules/oranoai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oranoai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oranoai-com/json-ld/oranoai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oranoai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oranoai-com/vocabulary/oranoai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oranoai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oranoai-com/data-model/oranoai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oranoai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/oranoai-com/authentication/oranoai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oranoai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/oranoai-com/conformance/oranoai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oranoai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oranoai-com/llms/oranoai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oranoai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oranoai-com/well-known/oranoai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oranoai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oranoai-com/hosts/oranoai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oranoai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oranoai-com/vendors/oranoai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oranoai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oranoai.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oranoai.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://oranoai.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://oranoai.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://oranoai.com/mcp/docs
- group: company
  title: ''
  type: Blog
  url: https://oranoai.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://oranoai.com/blog/connect-orano-claude-code-mcp.html
- group: auth
  href: https://artifacts.apis.io/oranoai-com/security/oranoai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oranoai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oranoai.com/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://oranoai.com/mcp/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: ORANO provides AI-powered tools that understand and transform video reels and short-form content. Users can download the free ORANO app on iOS and Android, or subscribe to ORANO Pro for advanced features. The platform also offers a web-based MCP service for creators and businesses, with pricing plans detailed on the site. ORANO’s ecosystem includes a blog, press resources, investor information, and community channels such as Discord. The company emphasizes privacy, terms of service, and support resources, all accessible via its main website.
image: https://oranoai.com/assets/social/orano-share-card.jpg?v=20261005
json_schemas:
- name: PostContextRequest
  property_count: 3
  slug: oranoai-com-post-context-request
- name: PostContextResponse
  property_count: 7
  slug: oranoai-com-post-context-response
- name: PostV1ProjectsIdContextRequest
  property_count: 3
  slug: oranoai-com-post-v1-projects-id-context-request
- name: PostV1ProjectsIdContextResponse
  property_count: 7
  slug: oranoai-com-post-v1-projects-id-context-response
- name: PostV1ProjectsProjectidRequest
  property_count: 3
  slug: oranoai-com-post-v1-projects-projectid-request
- name: PostV1ProjectsProjectidResponse
  property_count: 7
  slug: oranoai-com-post-v1-projects-projectid-response
jsonld:
- class_count: 8
  name: Oranoai Com Context
  property_count: 15
  slug: oranoai-com-context
layout: provider
modified: '2026-11-20'
name: ORANO
nav: Providers
network: true
overview: 'ORANO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Content, Platform, and Company.


  The ORANO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ORANO''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: ORANO Plans Pricing
  plan_count: 1
  slug: oranoai-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ORANO API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: oranoai-com-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 32.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ORANO Authentication
  slug: oranoai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ORANO Domain Security
  slug: oranoai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oranoai-com
tags:
- Artificial Intelligence
- Video
- Content
- Platform
- Company
website: https://oranoai.com/
---
