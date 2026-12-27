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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NoBounce Agentic Access
  operation_count: 8
  slug: nobounceapi-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://nobounceapi.com
  baseurl_source: declared
  description: The Domain API from NoBounce — 1 operation(s) for domain.
  name: NoBounce Domain API
  slug: nobounceapi-com-domain-api
- baseURL: https://nobounceapi.com
  baseurl_source: declared
  description: The Find Email API from NoBounce — 1 operation(s) for find email.
  name: NoBounce Find Email API
  slug: nobounceapi-com-find-email-api
- baseURL: https://nobounceapi.com
  baseurl_source: declared
  description: The Health API from NoBounce — 1 operation(s) for health.
  name: NoBounce Health API
  slug: nobounceapi-com-health-api
- baseURL: https://nobounceapi.com
  baseurl_source: declared
  description: The Validate API from NoBounce — 1 operation(s) for validate.
  name: NoBounce Validate API
  slug: nobounceapi-com-validate-api
- baseURL: https://nobounceapi.com
  baseurl_source: declared
  description: The Validate Bulk API from NoBounce — 1 operation(s) for validate bulk.
  name: NoBounce Validate Bulk API
  slug: nobounceapi-com-validate-bulk-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/nobounceapi-com/capabilities/nobounceapi-com-capability-edges.yml
  title: NoBounce Business Capability Map
  type: CapabilityMap
  url: capabilities/nobounceapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nobounceapi-com/agentic-access/nobounceapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nobounceapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nobounceapi-com/plans/nobounceapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nobounceapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/rules/nobounceapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nobounceapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/json-ld/nobounceapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nobounceapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/vocabulary/nobounceapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nobounceapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/data-model/nobounceapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nobounceapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/errors/nobounceapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nobounceapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nobounceapi-com/conformance/nobounceapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nobounceapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nobounceapi-com/llms/nobounceapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nobounceapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nobounceapi-com/mcp/nobounceapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nobounceapi-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nobounceapi-com/hosts/nobounceapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nobounceapi-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nobounceapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nobounceapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nobounceapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://nobounceapi.com/login
- group: auth
  href: https://artifacts.apis.io/nobounceapi-com/authentication/nobounceapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nobounceapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nobounceapi-com/security/nobounceapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nobounceapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nobounceapi.com/
created: '2026-11-19'
description: NoBounce provides real-time email verification and mailbox validation APIs designed for integration with workflow automation platforms such as n8n, Make, and Clay. The service checks email syntax, MX records, disposable addresses, catch‑all status, and performs zero‑send SMTP handshakes, delivering results in under 100 ms. It also offers domain intelligence and employee email lookup features, with transparent pricing and benchmark comparisons against competitors.
json_schemas:
- name: BulkValidationResponse
  property_count: 8
  slug: nobounceapi-com-bulk-validation-response
- name: ValidationResult
  property_count: 14
  slug: nobounceapi-com-validation-result
jsonld:
- class_count: 2
  name: Nobounceapi Com Context
  property_count: 22
  slug: nobounceapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at nobounceapi.com.
  name: NoBounce MCP Server
  slug: nobounceapi-com-mcp-yml
modified: '2026-11-19'
name: NoBounce
nav: Providers
network: true
overview: 'NoBounce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Domain API, Find Email API, Health API, and 2 more. Tagged areas include Email Verification, Automation, Data Validation, and Software-as-a-Service.


  The NoBounce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NoBounce''s developer surface includes pricing, authentication, and 17 more developer resources.'
plans:
- name: NoBounce Plans Pricing
  plan_count: 8
  slug: nobounceapi-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: NoBounce API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: nobounceapi-com-rules
score:
  band: developing
  composite: 39.4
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
    base: 39.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 11.6
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NoBounce Authentication
  slug: nobounceapi-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NoBounce Domain Security
  slug: nobounceapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nobounceapi-com
tags:
- Email Verification
- Automation
- Data Validation
- Software-as-a-Service
website: https://nobounceapi.com/
---
