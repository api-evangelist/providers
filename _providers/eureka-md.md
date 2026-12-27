---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: three_quarters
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EHR API for AI agents and integration, documented at the Eureka docs site.
  name: Eureka API
  slug: eureka-api
- baseURL: https://api.eureka.md
  baseurl_source: declared
  description: 'Eureka Health API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Eureka Health API
  slug: eureka-md-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/eureka-md/rules/eureka-md-rules.yml
  title: ''
  type: Spectral
  url: rules/eureka-md-rules.yml
- group: design
  href: https://artifacts.apis.io/eureka-md/json-ld/eureka-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eureka-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/eureka-md/vocabulary/eureka-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eureka-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eureka-md/data-model/eureka-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eureka-md-data-model.yml
- group: build
  href: https://artifacts.apis.io/eureka-md/cli/eureka-md-cli.yml
  title: ''
  type: CLI
  url: cli/eureka-md-cli.yml
- group: auth
  href: https://artifacts.apis.io/eureka-md/authentication/eureka-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eureka-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/eureka-md/conformance/eureka-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eureka-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eureka-md/llms/eureka-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eureka-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/eureka-md/mcp/eureka-md-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eureka-md-mcp.yml
- group: other
  href: https://artifacts.apis.io/eureka-md/hosts/eureka-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eureka-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/eureka-md/vendors/eureka-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eureka-md-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://eureka.md/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eureka.md/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eureka.md/privacy
- group: auth
  href: https://artifacts.apis.io/eureka-md/security/eureka-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eureka-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eureka.md/
- group: docs
  title: ''
  type: Documentation
  url: https://eureka.md/docs
- group: docs
  title: ''
  type: APIReference
  url: https://eureka.md/docs
- group: operate
  title: ''
  type: Support
  url: mailto:support@eurekahealth.com
- group: commercial
  href: https://artifacts.apis.io/eureka-md/terms/eureka-md-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eureka-md-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eureka-md/privacy/eureka-md-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eureka-md-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eureka-md/eligibility/eureka-md-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eureka-md-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eureka-md/ai-preferences/eureka-md-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eureka-md-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eureka-md/data-license/eureka-md-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eureka-md-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is publicly available but no machine-readable API contract (OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL) is provided.
  evidence:
  - status: 200
    url: https://eureka.md/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: We built Eureka to run our own clinic. Sina Hartung and Zain Memon started a thyroid clinic, spent their days on the phone with insurers, and built the software that became Eureka. Eureka answers phones, books visits, files prior auths, and works claims in the systems you already use.
image: https://eureka.md/logo.png
json_schemas:
- name: PostMcpRequest
  property_count: 3
  slug: eureka-md-post-mcp-request
jsonld:
- class_count: 1
  name: Eureka Md Context
  property_count: 3
  slug: eureka-md-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.eureka.md requiring an API key.
  name: Eureka Health MCP Server
  slug: eureka-md-mcp-yml
modified: '2026-11-07'
name: Eureka Health
nav: Providers
network: true
overview: 'Eureka Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Automation, Claims, Prior Authorization, and Software-as-a-Service.


  The Eureka Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eureka Health''s developer surface includes CLI, authentication, documentation, API reference, support, and 19 more developer resources.'
plans:
- name: Eureka Health Plans Pricing
  plan_count: 0
  slug: eureka-md-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Eureka Health Rate Limits
  slug: eureka-md-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Eureka Health API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: eureka-md-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 16.6
      score: 22.0
      weight: 0.15
    base: 32.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.09
  coverage:
    artifact_dirs: 29
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eureka Health Authentication
  slug: eureka-md-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Eureka Health Domain Security
  slug: eureka-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eureka-md
tags:
- Healthcare
- Automation
- Claims
- Prior Authorization
- Software-as-a-Service
website: https://eureka.md/
---
