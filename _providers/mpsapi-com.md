---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides access to mobile and residential proxy endpoints via REST. Supports reseller and direct developer usage with API key authentication.
  name: MPS Proxy API
  slug: mps-proxy-api
- description: 'mpsapi-com API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: mpsapi-com API
  slug: mpsapi-com-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/mpsapi-com/rate-limits/mpsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mpsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mpsapi-com/plans/mpsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mpsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mpsapi-com/rules/mpsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mpsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mpsapi-com/json-ld/mpsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mpsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mpsapi-com/vocabulary/mpsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mpsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mpsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mpsapi-com/data-model/mpsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mpsapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mpsapi-com/authentication/mpsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mpsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mpsapi-com/conformance/mpsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mpsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mpsapi-com/llms/mpsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mpsapi-com/mcp/mpsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mpsapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mpsapi-com/well-known/mpsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mpsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mpsapi-com/hosts/mpsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mpsapi-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mpsapi-com/security/mpsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mpsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mpsapi.com/en/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://mpsapi.com/en/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://mpsapi.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mpsapi.com/en/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mpsapi.com/en/privacypolicy.html
- group: operate
  title: ''
  type: Support
  url: https://mpsapi.com/en/
- group: commercial
  href: https://artifacts.apis.io/mpsapi-com/terms/mpsapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mpsapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mpsapi-com/privacy/mpsapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mpsapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mpsapi-com/eligibility/mpsapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mpsapi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mpsapi-com/data-license/mpsapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mpsapi-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: OpenAPI spec is mentioned in llms.txt but requires API key authentication, preventing public access.
  evidence:
  - status: 200
    url: https://mpsapi.com/en/reseller-api.html
  reason: auth-required
  state: gated
created: '2026-10-30'
description: MPS API provides mobile and residential proxy services via a RESTful API for developers and resellers. It offers proxy endpoints in 47 countries for mobile connections and in 178 countries for residential IPs, with a 16% reseller discount and flexible pricing. Users obtain an API key after sign‑up and can integrate the service into data collection, automation, and testing workflows. The platform emphasizes high‑availability, global coverage, and easy integration through standard HTTP requests.
image: https://mpsapi.com/build/images/logo/favico_api.svg?1790585629
json_schemas:
- name: GetApiHtmlResponse
  property_count: 7
  slug: mpsapi-com-get-api-html-response
jsonld:
- class_count: 1
  name: Mpsapi Com Context
  property_count: 7
  slug: mpsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mpsapi.com.
  name: mpsapi-com MCP Server
  slug: mpsapi-com-mcp-yml
modified: '2026-10-30'
name: mpsapi-com
nav: Providers
network: true
overview: 'mpsapi-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proxy, Mobile, Residential, and Reseller.


  The mpsapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mpsapi-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 20 more developer resources.'
plans:
- name: mpsapi-com Plans Pricing
  plan_count: 3
  slug: mpsapi-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: mpsapi-com Rate Limits
  slug: mpsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: mpsapi-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: mpsapi-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 37.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.41
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.2
    catalog_earned_first_party: 20.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 50.5
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mpsapi-com/mpsapi-com-2026-11-03T135900.png
security:
- kind: authentication
  name: mpsapi-com Authentication
  slug: mpsapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mpsapi-com Domain Security
  slug: mpsapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mpsapi-com
tags:
- Company
- Proxy
- Mobile
- Residential
- Reseller
website: https://mpsapi.com/
---
