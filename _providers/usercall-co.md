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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Usercall API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Usercall API
  slug: usercall-co-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/usercall-co/plans/usercall-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usercall-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usercall-co/rules/usercall-co-rules.yml
  title: ''
  type: Spectral
  url: rules/usercall-co-rules.yml
- group: design
  href: https://artifacts.apis.io/usercall-co/json-ld/usercall-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usercall-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/usercall-co/vocabulary/usercall-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usercall-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usercall-co/data-model/usercall-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usercall-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/usercall-co/conformance/usercall-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usercall-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usercall-co/llms/usercall-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usercall-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/usercall-co/mcp/usercall-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usercall-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usercall-co/well-known/usercall-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usercall-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/usercall-co/hosts/usercall-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usercall-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/usercall-co/vendors/usercall-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usercall-co-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.usercall.co/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usercall.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usercall.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usercall.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.usercall.co/auth/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://app.usercall.co/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.usercall.co/blog
- group: auth
  href: https://artifacts.apis.io/usercall-co/security/usercall-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usercall-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usercall.co/
created: '2026-11-27'
description: Usercall provides AI‑moderated interview tools and qualitative analysis platforms. It enables running AI‑moderated interviews, analyzing transcripts, surveys and voice‑of‑customer data in one place, with themes tied to real quotes. Supports 50+ languages and pricing starts from $89 a month. The service helps businesses gather and interpret customer insights efficiently.
image: https://www.usercall.co/og.png
json_schemas:
- name: GetApiV1AgentStudiesResponse
  property_count: 1
  slug: usercall-co-get-api-v1-agent-studies-response
- name: PostApiV1AgentStudiesRequest
  property_count: 12
  slug: usercall-co-post-api-v1-agent-studies-request
- name: PostApiV1AgentStudiesResponse
  property_count: 13
  slug: usercall-co-post-api-v1-agent-studies-response
- name: PostApiV1AgentTriggersRequest
  property_count: 12
  slug: usercall-co-post-api-v1-agent-triggers-request
- name: PostApiV1AgentTriggersResponse
  property_count: 6
  slug: usercall-co-post-api-v1-agent-triggers-response
jsonld:
- class_count: 5
  name: Usercall Co Context
  property_count: 36
  slug: usercall-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.usercall.co.
  name: Usercall MCP Server
  slug: usercall-co-mcp-yml
modified: '2026-11-27'
name: Usercall
nav: Providers
network: true
overview: 'Usercall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Interviews, Qualitative Analysis, Research, Product Management, and Customer Experience.


  The Usercall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Usercall''s developer surface includes pricing, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Usercall Plans Pricing
  plan_count: 4
  slug: usercall-co-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Usercall API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: usercall-co-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 31.5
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Usercall Domain Security
  slug: usercall-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usercall-co
tags:
- Interviews
- Qualitative Analysis
- Research
- Product Management
- Customer Experience
- Market Research
website: https://usercall.co/
---
