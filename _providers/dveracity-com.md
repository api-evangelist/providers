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
    agent_card: flavored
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 39.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.dveracity.com
  baseurl_source: declared
  description: 'dVeracity API as documented publicly: 91 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: dVeracity API
  slug: dveracity-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/dveracity-com/plans/dveracity-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dveracity-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dveracity-com/rules/dveracity-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dveracity-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dveracity-com/json-ld/dveracity-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dveracity-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dveracity-com/vocabulary/dveracity-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dveracity-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dveracity-com/data-model/dveracity-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dveracity-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dveracity.com/trust
- group: auth
  title: ''
  type: Security
  url: https://dveracity.com/trust
- group: auth
  href: https://artifacts.apis.io/dveracity-com/authentication/dveracity-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dveracity-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dveracity-com/conformance/dveracity-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dveracity-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dveracity-com/llms/dveracity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dveracity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/dveracity-com/a2a/dveracity-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dveracity-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dveracity-com/mcp/dveracity-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dveracity-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dveracity-com/well-known/dveracity-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dveracity-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dveracity-com/well-known/dveracity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dveracity-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dveracity-com/hosts/dveracity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dveracity-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dveracity.com/terms
- group: operate
  title: ''
  type: Support
  url: https://dveracity.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dveracity.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dveracity.com/docs/claude
- group: commercial
  title: ''
  type: Pricing
  url: https://dveracity.com/pricing
- group: auth
  href: https://artifacts.apis.io/dveracity-com/scopes/dveracity-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dveracity-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/dveracity-com/security/dveracity-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dveracity-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dveracity-com/security/dveracity-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dveracity-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dveracity-com/security/dveracity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dveracity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dveracity.com/
coverage:
  checked: '2026-11-06'
  detail: Provider docs are served as JavaScript-rendered pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dveracity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: dVeracity provides an enterprise‑grade emissions verification platform built on Open Group standards. It offers Open Footprint, O‑DEF, and PACT‑compliant carbon accounting, enabling organizations to independently verify and report their greenhouse‑gas emissions with transparent, auditable data models and tools.
finops:
- has_sources: true
  method: derived
  name: dVeracity Finops
  primary_unit: subscription
  service_category: ''
  slug: dveracity-com-finops
  template: false
json_schemas:
- name: PostDdmsEnvironmentV1CalculationsRequest
  property_count: 3
  slug: dveracity-com-post-ddms-environment-v1-calculations-request
- name: PostDdmsEnvironmentV1EmissionsRequest
  property_count: 3
  slug: dveracity-com-post-ddms-environment-v1-emissions-request
- name: PostDdmsEnvironmentV1ReportsGenerateRequest
  property_count: 3
  slug: dveracity-com-post-ddms-environment-v1-reports-generate-request
jsonld:
- class_count: 3
  name: Dveracity Com Context
  property_count: 3
  slug: dveracity-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.dveracity.com.
  name: dVeracity MCP Server
  slug: dveracity-com-mcp-yml
modified: '2026-11-06'
name: dVeracity
nav: Providers
network: true
overview: 'dVeracity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Emissions, Verification, Carbon Accounting, and Open Standard.


  The dVeracity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  dVeracity''s developer surface includes authentication, support, documentation, pricing, and 21 more developer resources.'
plans:
- name: dVeracity Plans Pricing
  plan_count: 7
  slug: dveracity-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: dVeracity API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 2
  slug: dveracity-com-rules
scopes:
- name: dVeracity Scopes
  scope_count: 7
  slug: dveracity-com-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 37.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 25.6
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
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
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: dVeracity Authentication
  slug: dveracity-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: dVeracity Domain Security
  slug: dveracity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: dVeracity Vulnerability Disclosure
  slug: dveracity-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: dVeracity Trust Center
  slug: dveracity-com-trust-center
  summary_line: trust center published
slug: dveracity-com
tags:
- Company
- Emissions
- Verification
- Carbon Accounting
- Open Standard
website: https://dveracity.com/
---
