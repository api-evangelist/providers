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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Embedded credit infrastructure API providing lending, credit decisioning, and financing tools.
  name: Lendflow API
  slug: lendflow-api-2
- baseURL: https://api.lendflow.com
  baseurl_source: declared
  description: Lendflow API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Lendflow API
  slug: lendflow-api
artifact_total: 12
asyncapis:
- description: ''
  name: Lendflow Webhooks
  slug: lendflow-webhooks
common:
- group: design
  href: https://artifacts.apis.io/lendflow/rules/lendflow-rules.yml
  title: ''
  type: Spectral
  url: rules/lendflow-rules.yml
- group: design
  href: https://artifacts.apis.io/lendflow/json-ld/lendflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lendflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/lendflow/vocabulary/lendflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lendflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lendflow/asyncapi/lendflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lendflow-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lendflow/data-model/lendflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lendflow-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lendflow/authentication/lendflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lendflow-authentication.yml
- group: design
  href: https://artifacts.apis.io/lendflow/conformance/lendflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lendflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lendflow/llms/lendflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/lendflow/well-known/lendflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lendflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/lendflow/hosts/lendflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lendflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/lendflow/vendors/lendflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lendflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendflow.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lendflow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendflow.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lendflow.com/api-reference/authentication/get-bearer-token
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lendflow.com/lendflow-external/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/lendflow/security/lendflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lendflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lendflow.com/resources/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lendflow.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.lendflow.com/resources/blog
- group: company
  title: ''
  type: AboutUs
  url: https://www.lendflow.com/company/about-us
coverage:
  checked: '2026-12-05'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.lendflow.com/api-reference/authentication/get-bearer-token
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Lendflow provides a versatile embedded credit infrastructure, enabling businesses to integrate lending, credit decisioning, and financing tools directly into their products. The platform offers modular solutions such as data‑graph analytics, borrower platforms, AI‑powered communications, and real‑time risk insights, aiming to make financial services more open, fair, and accessible.
image: https://cdn.prod.website-files.com/671cedc8d0131ab95037c9a2/67e2d66a6e6fb5c0163ebaa8_Lendflow%20Webclip%20v2.png
json_schemas:
- name: GetApiV1AuthLoginResponse
  property_count: 3
  slug: lendflow-get-api-v1-auth-login-response
- name: PostApiApplicationsWorkflowRequest
  property_count: 6
  slug: lendflow-post-api-applications-workflow-request
- name: PostApiV1AuthLoginResponse
  property_count: 3
  slug: lendflow-post-api-v1-auth-login-response
- name: PutApiApplicationsApplicationidWorkflowRequest
  property_count: 2
  slug: lendflow-put-api-applications-applicationid-workflow-request
jsonld:
- class_count: 4
  name: Lendflow Context
  property_count: 9
  slug: lendflow-context
layout: provider
modified: '2026-12-05'
name: Lendflow
nav: Providers
network: true
overview: 'Lendflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Embedded Credit, Lending Platform, Software-as-a-Service, and Financial Services.


  The Lendflow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lendflow''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Lendflow Plans Pricing
  plan_count: 0
  slug: lendflow-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lendflow API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: lendflow-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/lendflow/lendflow-2026-12-08T224355.png
security:
- kind: authentication
  name: Lendflow Authentication
  slug: lendflow-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lendflow Domain Security
  slug: lendflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lendflow
tags:
- Fintech
- Embedded Credit
- Lending Platform
- Software-as-a-Service
- Financial Services
website: https://www.lendflow.com/
---
