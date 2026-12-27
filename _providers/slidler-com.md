---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Slidler Agentic Access
  operation_count: 3
  slug: slidler-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://slidler.com
  baseurl_source: declared
  description: The Carousel API from Slidler — 1 operation(s) for carousel.
  name: Slidler Carousel API
  slug: slidler-com-carousel-api
- baseURL: https://slidler.com
  baseurl_source: declared
  description: The Mcp API from Slidler — 1 operation(s) for mcp.
  name: Slidler MCP API
  slug: slidler-com-mcp-api
- baseURL: https://slidler.com
  baseurl_source: declared
  description: The Pdf API from Slidler — 1 operation(s) for pdf.
  name: Slidler PDF API
  slug: slidler-com-pdf-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/slidler-com/capabilities/slidler-com-capability-edges.yml
  title: Slidler Business Capability Map
  type: CapabilityMap
  url: capabilities/slidler-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slidler-com/agentic-access/slidler-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slidler-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/slidler-com/rules/slidler-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slidler-com-rules.yml
- group: design
  href: https://artifacts.apis.io/slidler-com/json-ld/slidler-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slidler-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/slidler-com/vocabulary/slidler-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slidler-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slidler-com/data-model/slidler-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slidler-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/slidler-com/errors/slidler-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slidler-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slidler-com/conformance/slidler-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slidler-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slidler-com/llms/slidler-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidler-com-llms.txt
- group: other
  href: https://artifacts.apis.io/slidler-com/a2a/slidler-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/slidler-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/slidler-com/well-known/slidler-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slidler-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slidler-com/hosts/slidler-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slidler-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slidler-com/vendors/slidler-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slidler-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slidler-com/security/slidler-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidler-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidler.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidler.com/impressum/
created: '2026-11-24'
description: Slidler provides a free AI-powered carousel maker that transforms any link, YouTube video, or text into a ready‑to‑post carousel for LinkedIn and Instagram. Users paste a URL or text, the service extracts key points, generates 6‑10 slides, and allows editing before exporting as PDF or PNG. The tool runs entirely in the browser, requires no sign‑up, and is offered at no cost, making it accessible for marketers, creators, and social media managers seeking quick, engaging visual content.
json_schemas:
- name: Carousel
  property_count: 11
  slug: slidler-com-carousel
jsonld:
- class_count: 2
  name: Slidler Com Context
  property_count: 13
  slug: slidler-com-context
layout: provider
modified: '2026-11-24'
name: Slidler
nav: Providers
network: true
overview: 'Slidler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Carousel API, MCP API, and PDF API. Tagged areas include Artificial Intelligence, Carousel, Social Media, and No Sign Up.


  The Slidler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Slidler API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: slidler-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 65.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Slidler Domain Security
  slug: slidler-com-domain-security
  summary_line: TLSv1.3
slug: slidler-com
tags:
- Artificial Intelligence
- Carousel
- Social Media
- No Sign Up
website: https://slidler.com/
---
