---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Consent-enforced access to normalized patient‑authorized records. Production access is free and self‑serve with a FinchNode account.
  name: FinchNode Developer API
  slug: finchnode-developer-api
- baseURL: https://api.finchnode.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Production access is free and self-serve with a FinchNode account at https://finchnode.com/signup. Live access requires production credentials, a supported source, and patient authorization and consen
  name: FinchNode Developer API API
  slug: finchnode-developer-api-api
artifact_total: 17
asyncapis:
- description: ''
  name: Finchnode Com Webhooks
  slug: finchnode-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/finchnode-com/rules/finchnode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/finchnode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/json-ld/finchnode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finchnode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/finchnode-com/vocabulary/finchnode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finchnode-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/conventions/finchnode-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finchnode-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/conformance/finchnode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finchnode-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/finchnode-com/rate-limits/finchnode-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finchnode-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finchnode-com/plans/finchnode-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finchnode-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/asyncapi/finchnode-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finchnode-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/data-model/finchnode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finchnode-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/conventions/finchnode-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finchnode-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finchnode-com/authentication/finchnode-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finchnode-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/finchnode-com/errors/finchnode-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finchnode-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/finchnode-com/llms/finchnode-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finchnode-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/finchnode-com/mcp/finchnode-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finchnode-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/finchnode-com/hosts/finchnode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finchnode-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/finchnode-com/vendors/finchnode-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finchnode-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finchnode-com/security/finchnode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finchnode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finchnode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://finchnode.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://finchnode.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://finchnode.com/docs/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://finchnode.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://finchnode.com/signup
created: '2026-10-30'
description: FinchNode provides a free, production‑grade, patient‑authorized Electronic Health Record (EHR) API. Developers can self‑serve access to real patient‑authorized records via a unified API that normalizes data from 17+ EHR and payer integrations. The platform offers a synthetic sandbox, hosted consent, webhooks, and tiered pricing, with a free tier for one production application and a paid tier for expanded usage.
finops:
- has_sources: true
  method: derived
  name: finchnode-com Finops
  primary_unit: subscription
  service_category: ''
  slug: finchnode-com-finops
  template: false
image: https://finchnode.com/og.png?v=finch1
json_schemas:
- name: ConformanceReport
  property_count: 13
  slug: finchnode-com-conformance-report
- name: ConformanceRun
  property_count: 15
  slug: finchnode-com-conformance-run
- name: ConnectSession
  property_count: 17
  slug: finchnode-com-connect-session
- name: ConsentReceipt
  property_count: 18
  slug: finchnode-com-consent-receipt
- name: TefcaExport
  property_count: 11
  slug: finchnode-com-tefca-export
- name: TefcaSession
  property_count: 16
  slug: finchnode-com-tefca-session
jsonld:
- class_count: 41
  name: Finchnode Com Context
  property_count: 128
  slug: finchnode-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.finchnode.com requiring an API key.
  name: finchnode-com MCP Server
  slug: finchnode-com-mcp-yml
modified: '2026-10-30'
name: finchnode-com
nav: Providers
network: true
overview: 'finchnode-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FinchNode Developer API API, and 1 more. Tagged areas include Company, Healthcare, Electronic Health Records, and Open Data.


  The finchnode-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  finchnode-com''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: finchnode-com Plans Pricing
  plan_count: 2
  slug: finchnode-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: finchnode-com Rate Limits
  slug: finchnode-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: finchnode-com API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 4
  slug: finchnode-com-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 41.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 57.4
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/finchnode-com/finchnode-com-2026-11-03T132021.png
security:
- kind: authentication
  name: finchnode-com Authentication
  slug: finchnode-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: finchnode-com Domain Security
  slug: finchnode-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finchnode-com
tags:
- Company
- Healthcare
- Electronic Health Records
- Open Data
website: https://finchnode.com/
---
