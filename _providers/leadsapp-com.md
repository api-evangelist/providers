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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
- description: LeadsApp developer API documented at https://leadsapp.com/docs
  name: LeadsApp API
  slug: leadsapp-api
- baseURL: https://app.leadsapp.com
  baseurl_source: declared
  description: 'LeadsApp API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LeadsApp API
  slug: leadsapp-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/leadsapp-com/plans/leadsapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadsapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadsapp-com/rules/leadsapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadsapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadsapp-com/json-ld/leadsapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadsapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadsapp-com/vocabulary/leadsapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadsapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadsapp-com/data-model/leadsapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadsapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadsapp-com/conformance/leadsapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadsapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadsapp-com/llms/leadsapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadsapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/leadsapp-com/hosts/leadsapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadsapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadsapp-com/vendors/leadsapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadsapp-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://leadsapp.com/integrations/webhook
- group: auth
  title: ''
  type: Security
  url: https://leadsapp.com/security
- group: start
  title: ''
  type: Login
  url: https://app.leadsapp.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://leadsapp.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://leadsapp.com/blog/what-to-ask-a-new-client-inquiry-before-the-first-call
- group: auth
  href: https://artifacts.apis.io/leadsapp-com/security/leadsapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadsapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadsapp-com/security/leadsapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadsapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadsapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://leadsapp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://leadsapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://leadsapp.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://leadsapp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadsapp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadsapp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://leadsapp.com/help
coverage:
  checked: '2026-11-15'
  detail: Provider docs are public HTML but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://leadsapp.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadsApp provides AI-powered inbound lead handling, automatically responding to emails and form submissions within a minute. The platform offers free tools for email verification and contact permission checks, integrates with various CRMs, and supports a native MCP server and REST API for developers. It targets agencies, consultants, law firms, real estate agents, and other professionals seeking faster lead conversion.
image: https://leadsapp.com/opengraph-image?7dbc0d0aa88ea83a
json_schemas:
- name: GetApiV1MeResponse
  property_count: 3
  slug: leadsapp-com-get-api-v1-me-response
- name: PostApiFormsKeyRequest
  property_count: 3
  slug: leadsapp-com-post-api-forms-key-request
- name: PostApiV1RevealRequest
  property_count: 1
  slug: leadsapp-com-post-api-v1-reveal-request
- name: PostApiV1RevealResponse
  property_count: 4
  slug: leadsapp-com-post-api-v1-reveal-response
- name: PostApiV1SearchRequest
  property_count: 6
  slug: leadsapp-com-post-api-v1-search-request
- name: PostApiV1SearchResponse
  property_count: 5
  slug: leadsapp-com-post-api-v1-search-response
jsonld:
- class_count: 6
  name: Leadsapp Com Context
  property_count: 20
  slug: leadsapp-com-context
layout: provider
modified: '2026-11-15'
name: LeadsApp
nav: Providers
network: true
overview: 'LeadsApp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Lead Management, Automation, Software-as-a-Service, and CRM.


  The LeadsApp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeadsApp''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: LeadsApp Plans Pricing
  plan_count: 4
  slug: leadsapp-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LeadsApp API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: leadsapp-com-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 26.2
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 41.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadsapp-com/leadsapp-com-2026-12-08T224138.png
security:
- kind: domain-security
  name: LeadsApp Domain Security
  slug: leadsapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LeadsApp Vulnerability Disclosure
  slug: leadsapp-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: leadsapp-com
tags:
- Artificial Intelligence
- Lead Management
- Automation
- Software-as-a-Service
- CRM
website: https://leadsapp.com/
---
