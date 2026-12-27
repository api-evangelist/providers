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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Jinn Agentic Access
  operation_count: 2
  slug: jinn-works-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.jinn.works
  baseurl_source: declared
  description: The single MCP endpoint. Transport is JSON-RPC 2.0 over HTTP POST.
  name: Jinn MCP gateway API
  slug: jinn-works-mcp-gateway-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/jinn-works/capabilities/jinn-works-capability-edges.yml
  title: Jinn Business Capability Map
  type: CapabilityMap
  url: capabilities/jinn-works-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jinn-works/agentic-access/jinn-works-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jinn-works-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/jinn-works/plans/jinn-works-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jinn-works-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jinn-works/rules/jinn-works-rules.yml
  title: ''
  type: Spectral
  url: rules/jinn-works-rules.yml
- group: design
  href: https://artifacts.apis.io/jinn-works/json-ld/jinn-works-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jinn-works-context.jsonld
- group: design
  href: https://artifacts.apis.io/jinn-works/vocabulary/jinn-works-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jinn-works-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jinn-works/data-model/jinn-works-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jinn-works-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jinn-works/authentication/jinn-works-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jinn-works-authentication.yml
- group: design
  href: https://artifacts.apis.io/jinn-works/errors/jinn-works-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jinn-works-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jinn-works/conformance/jinn-works-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jinn-works-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jinn-works/llms/jinn-works-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jinn-works-llms.txt
- group: agent
  href: https://artifacts.apis.io/jinn-works/well-known/jinn-works-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jinn-works-well-known.yml
- group: other
  href: https://artifacts.apis.io/jinn-works/hosts/jinn-works-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jinn-works-hosts.yml
- group: other
  href: https://artifacts.apis.io/jinn-works/vendors/jinn-works-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jinn-works-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jinn-works/security/jinn-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jinn-works-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jinn.works/
- group: docs
  title: ''
  type: Documentation
  url: https://jinn.works/how-it-works
- group: docs
  title: ''
  type: APIReference
  url: https://jinn.works/how-it-works/schema
- group: start
  title: ''
  type: GettingStarted
  url: https://jinn.works/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://jinn.works/contact
- group: company
  title: ''
  type: Blog
  url: https://jinn.works/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jinn.works/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jinn.works/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jinn.works/privacy
created: '2026-11-12'
description: Jinn provides an AI operating system for consumer brands, enabling on‑brand content creation, measurement, and strategic insights. The platform offers products such as Agents, Ghost, Vermeer, Silver, Fama, and Chart, each delivering AI‑driven design, writing, measurement, and brand DNA analysis. Jinn’s mission is to help agencies, e‑commerce businesses, and marketers automate brand communication while maintaining authenticity and compliance.
image: https://jinn.works/opengraph-image
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: jinn-works-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: jinn-works-json-rpc-response
jsonld:
- class_count: 2
  name: Jinn Works Context
  property_count: 6
  slug: jinn-works-context
layout: provider
modified: '2026-11-12'
name: Jinn
nav: Providers
network: true
overview: 'Jinn publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP gateway API. Tagged areas include Artificial Intelligence, Marketing, Brands, Software-as-a-Service, and Consumer.


  The Jinn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jinn''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Jinn Plans Pricing
  plan_count: 29
  slug: jinn-works-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Jinn API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: jinn-works-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jinn-works/jinn-works-2026-12-08T221832.png
security:
- kind: authentication
  name: Jinn Authentication
  slug: jinn-works-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jinn Domain Security
  slug: jinn-works-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jinn-works
tags:
- Artificial Intelligence
- Marketing
- Brands
- Software-as-a-Service
- Consumer
website: https://jinn.works/
---
