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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Qualisend Agentic Access
  operation_count: 5
  slug: qualisend-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.qualisend.com/api/v1
  baseurl_source: declared
  description: Credit balance and webhook configuration.
  name: Qualisend Account API
  slug: qualisend-com-account-api
- baseURL: https://app.qualisend.com/api/v1
  baseurl_source: declared
  description: Poll job status, summary counts, and per-address results.
  name: Qualisend Jobs API
  slug: qualisend-com-jobs-api
- baseURL: https://app.qualisend.com/api/v1
  baseurl_source: declared
  description: Verify single addresses and register bulk jobs.
  name: Qualisend Verification API
  slug: qualisend-com-verification-api
artifact_total: 14
asyncapis:
- description: ''
  name: Qualisend Com Webhooks
  slug: qualisend-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/qualisend-com/agentic-access/qualisend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qualisend-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/rules/qualisend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/qualisend-com-rules.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/json-ld/qualisend-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qualisend-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/qualisend-com/vocabulary/qualisend-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qualisend-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/asyncapi/qualisend-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qualisend-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/data-model/qualisend-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qualisend-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/conventions/qualisend-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qualisend-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/conventions/qualisend-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qualisend-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualisend.com/security
- group: design
  href: https://artifacts.apis.io/qualisend-com/errors/qualisend-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qualisend-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qualisend-com/conformance/qualisend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qualisend-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qualisend-com/llms/qualisend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualisend-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/qualisend-com/well-known/qualisend-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qualisend-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/qualisend-com/well-known/qualisend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qualisend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qualisend-com/hosts/qualisend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualisend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qualisend-com/vendors/qualisend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qualisend-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qualisend-com/authentication/qualisend-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualisend-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qualisend-com/security/qualisend-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualisend-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qualisend-com/security/qualisend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualisend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qualisend.com/
created: '2026-11-22'
description: Qualisend provides email verification services that protect sender reputation by checking deliverability, syntax, DNS, disposable, role, and typo errors. Users can verify single addresses or bulk lists via a web UI, API, or integrations with major email marketing tools. The platform offers free credits, pricing plans, and additional features like blacklist monitoring, domain health checks, and DMARC reporting, aiming to reduce bounces and improve email marketing ROI.
json_schemas:
- name: BulkCsv
  property_count: 5
  slug: qualisend-com-bulk-csv
- name: BulkPaste
  property_count: 3
  slug: qualisend-com-bulk-paste
- name: Job
  property_count: 11
  slug: qualisend-com-job
- name: Result
  property_count: 8
  slug: qualisend-com-result
jsonld:
- class_count: 10
  name: Qualisend Com Context
  property_count: 33
  slug: qualisend-com-context
layout: provider
modified: '2026-11-22'
name: Qualisend
nav: Providers
network: true
overview: 'Qualisend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Jobs API, and Verification API. Tagged areas include Email Verification, Marketing, Software-as-a-Service, and Tools.


  The Qualisend catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Qualisend''s developer surface includes authentication and 19 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Qualisend API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: qualisend-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Qualisend Authentication
  slug: qualisend-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qualisend Domain Security
  slug: qualisend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qualisend Trust Center
  slug: qualisend-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: qualisend-com
tags:
- Email Verification
- Marketing
- Software-as-a-Service
- Tools
website: https://qualisend.com/
---
