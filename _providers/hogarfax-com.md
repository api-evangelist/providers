---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Spanish property and cadastral data REST API delivering risk assessments via asynchronous JSON responses and PDF reports.
  name: Hogarfax API
  slug: hogarfax-api
- description: Hogarfax API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Hogarfax API
  slug: hogarfax-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/hogarfax-com/capabilities/hogarfax-com-capability-edges.yml
  title: Hogarfax Business Capability Map
  type: CapabilityMap
  url: capabilities/hogarfax-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hogarfax-com/plans/hogarfax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hogarfax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hogarfax-com/rules/hogarfax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hogarfax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hogarfax-com/json-ld/hogarfax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hogarfax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hogarfax-com/vocabulary/hogarfax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hogarfax-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hogarfax-com/data-model/hogarfax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hogarfax-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hogarfax.com/contacto
- group: design
  href: https://artifacts.apis.io/hogarfax-com/conformance/hogarfax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hogarfax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hogarfax-com/llms/hogarfax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hogarfax-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hogarfax-com/mcp/hogarfax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hogarfax-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hogarfax-com/well-known/hogarfax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hogarfax-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hogarfax-com/well-known/hogarfax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hogarfax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hogarfax-com/hosts/hogarfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hogarfax-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hogarfax.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hogarfax.com/privacidad
- group: commercial
  title: ''
  type: Pricing
  url: https://hogarfax.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://hogarfax.com/login
- group: other
  title: ''
  type: Leadership
  url: https://hogarfax.com/en/team
- group: company
  title: ''
  type: Blog
  url: https://hogarfax.com/blog
- group: auth
  href: https://artifacts.apis.io/hogarfax-com/security/hogarfax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hogarfax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hogarfax-com/security/hogarfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hogarfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hogarfax.com
- group: docs
  title: ''
  type: Documentation
  url: https://hogarfax.com/profesionales/api
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://hogarfax.com/profesionales/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Hogarfax provides a Spanish property and cadastral data REST API that delivers risk assessments for real‑estate purchases. It offers asynchronous JSON responses and PDF reports covering flood risk, radon levels, urban planning constraints and more, based on address or cadastral reference. The service is aimed at buyers, agents and insurers seeking comprehensive pre‑purchase insights.
image: https://hogarfax.com/static/og/og-home-es.png
json_schemas:
- name: GetApiV1SiteReportsIdResponse
  property_count: 4
  slug: hogarfax-com-get-api-v1-site-reports-id-response
- name: PostApiV1SiteReportsRequest
  property_count: 1
  slug: hogarfax-com-post-api-v1-site-reports-request
jsonld:
- class_count: 2
  name: Hogarfax Com Context
  property_count: 5
  slug: hogarfax-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hogarfax.com.
  name: Hogarfax MCP Server
  slug: hogarfax-com-mcp-yml
modified: '2026-12-08'
name: Hogarfax
nav: Providers
network: true
overview: 'Hogarfax is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Data, and Risk Assessment.


  The Hogarfax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hogarfax''s developer surface includes pricing, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Hogarfax Plans Pricing
  plan_count: 6
  slug: hogarfax-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Hogarfax API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: hogarfax-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 11.6
    discoverability: 70.0
    operational_transparency: 9.5
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hogarfax Domain Security
  slug: hogarfax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hogarfax Vulnerability Disclosure
  slug: hogarfax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hogarfax-com
tags:
- Company
- Real Estate
- Property Data
- Risk Assessment
website: https://hogarfax.com
---
