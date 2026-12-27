---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Vidia provides an AI‑enhanced API and MCP platform for generating and managing media content.
  name: Vidia API
  slug: vidia-api
- baseURL: https://vidia.kr
  baseurl_source: declared
  description: VIDIA API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VIDIA API
  slug: vidia-kr-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/vidia-kr/capabilities/vidia-kr-capability-edges.yml
  title: VIDIA Business Capability Map
  type: CapabilityMap
  url: capabilities/vidia-kr-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vidia-kr/plans/vidia-kr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidia-kr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vidia-kr/rules/vidia-kr-rules.yml
  title: ''
  type: Spectral
  url: rules/vidia-kr-rules.yml
- group: design
  href: https://artifacts.apis.io/vidia-kr/json-ld/vidia-kr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidia-kr-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidia-kr/vocabulary/vidia-kr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidia-kr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vidia-kr/data-model/vidia-kr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidia-kr-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidia-kr/conventions/vidia-kr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vidia-kr-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidia-kr/conventions/vidia-kr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidia-kr-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://vidia.kr/legal/terms
- group: design
  href: https://artifacts.apis.io/vidia-kr/conformance/vidia-kr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidia-kr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidia-kr/mcp/vidia-kr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidia-kr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vidia-kr/well-known/vidia-kr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vidia-kr-security.txt
- group: agent
  href: https://artifacts.apis.io/vidia-kr/well-known/vidia-kr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidia-kr-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidia-kr/hosts/vidia-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidia-kr-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://vidia.kr/status
- group: start
  title: ''
  type: Sandbox
  url: https://vidia.kr/console
- group: start
  title: ''
  type: Login
  url: https://vidia.kr/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vidia.kr/developers
- group: auth
  href: https://artifacts.apis.io/vidia-kr/security/vidia-kr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vidia-kr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vidia-kr/security/vidia-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidia-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidia.kr/
- group: docs
  title: ''
  type: Documentation
  url: https://vidia.kr/help
- group: start
  title: ''
  type: GettingStarted
  url: https://vidia.kr/signup
- group: operate
  title: ''
  type: Support
  url: https://vidia.kr/help/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://vidia.kr/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidia.kr/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidia.kr/legal/privacy
coverage:
  checked: '2026-11-28'
  detail: Developers page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://vidia.kr/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: VIDIA provides an AI-powered video creation platform that enables users to generate professional-quality videos with a single click. The service offers a marketplace of pre‑made packages, customizable templates, and a console for managing projects, points, and subscriptions. Users can browse showcases, purchase packages, and access help resources. VIDIA emphasizes user‑generated content, AI assistance, and transparent pricing, with detailed legal pages covering terms, privacy, refunds, and rights.
image: https://vidia.kr/img/brand/og-default.jpg
json_schemas:
- name: PostApiV1PackagesRequest
  property_count: 2
  slug: vidia-kr-post-api-v1-packages-request
- name: PostApiV1QuotesRequest
  property_count: 2
  slug: vidia-kr-post-api-v1-quotes-request
- name: PostApiV1RunsRequest
  property_count: 4
  slug: vidia-kr-post-api-v1-runs-request
jsonld:
- class_count: 3
  name: Vidia Kr Context
  property_count: 6
  slug: vidia-kr-context
layout: provider
mcp_servers:
- description: Remote MCP server at vidia.kr.
  name: VIDIA MCP Server
  slug: vidia-kr-mcp-yml
modified: '2026-11-28'
name: VIDIA
nav: Providers
network: true
overview: 'VIDIA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Platform, and Software-as-a-Service.


  The VIDIA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VIDIA''s developer surface includes sandbox, documentation, getting-started guide, support, pricing, and 22 more developer resources.'
plans:
- name: VIDIA Plans Pricing
  plan_count: 3
  slug: vidia-kr-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: VIDIA API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: vidia-kr-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 41.9
    discoverability: 70.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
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
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VIDIA Domain Security
  slug: vidia-kr-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: VIDIA Vulnerability Disclosure
  slug: vidia-kr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vidia-kr
tags:
- Company
- Artificial Intelligence
- Video
- Platform
- Software-as-a-Service
website: https://vidia.kr/
---
