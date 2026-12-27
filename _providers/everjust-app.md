---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read and write a workspace's data from another system. Every workspace exposes the same data through four transports, all at your workspace URL and all authenticated by a per-user API key.
  name: External API
  slug: external-api
- baseURL: https://acme.everjust.app
  baseurl_source: declared
  description: 'EVERJUST.APP API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: EVERJUST.APP API
  slug: everjust-app-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/everjust-app/plans/everjust-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everjust-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everjust-app/rules/everjust-app-rules.yml
  title: ''
  type: Spectral
  url: rules/everjust-app-rules.yml
- group: design
  href: https://artifacts.apis.io/everjust-app/json-ld/everjust-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everjust-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/everjust-app/vocabulary/everjust-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everjust-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/everjust-app/data-model/everjust-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everjust-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://everjust.app/docs/getting-started/security
- group: auth
  href: https://artifacts.apis.io/everjust-app/authentication/everjust-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everjust-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/everjust-app/conformance/everjust-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everjust-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everjust-app/llms/everjust-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everjust-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/everjust-app/well-known/everjust-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everjust-app-security.txt
- group: agent
  href: https://artifacts.apis.io/everjust-app/well-known/everjust-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everjust-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/everjust-app/hosts/everjust-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everjust-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/everjust-app/security/everjust-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everjust-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everjust-app/security/everjust-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everjust-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everjust.app/
- group: docs
  title: ''
  type: APIReference
  url: https://everjust.app/docs/developer/reference
- group: company
  title: ''
  type: Blog
  url: https://everjust.app/apps/blog
- group: docs
  title: ''
  type: Documentation
  url: https://everjust.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://everjust.app/docs/getting-started
- group: start
  title: ''
  type: Login
  url: https://everjust.app/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://everjust.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everjust.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://everjust.app/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everjust.app/terms
- group: commercial
  href: https://artifacts.apis.io/everjust-app/terms/everjust-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everjust-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everjust-app/privacy/everjust-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everjust-app-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is publicly readable but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec is published.
  evidence:
  - status: 404
    url: https://everjust.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EVERJUST is a private business workspace where every app shares one customer record. CRM, invoicing, projects, payroll, mail and phones on your own database, under your brand — one flat license, no per-seat pricing.
image: https://everjust.app/static/img/og-card.jpg?v=1793214528
json_schemas:
- name: PostJson2CrmLeadCreateRequest
  property_count: 1
  slug: everjust-app-post-json2-crm-lead-create-request
- name: PostJson2CrmLeadSearchReadRequest
  property_count: 3
  slug: everjust-app-post-json2-crm-lead-search-read-request
- name: PostJson2EverjustMailAccountComposeSendRequest
  property_count: 4
  slug: everjust-app-post-json2-everjust-mail-account-compose-send-request
- name: PostJson2EverjustMailAccountDraftSaveRequest
  property_count: 2
  slug: everjust-app-post-json2-everjust-mail-account-draft-save-request
- name: PostJson2EverjustMailAccountSetFlagsRequest
  property_count: 2
  slug: everjust-app-post-json2-everjust-mail-account-set-flags-request
- name: PostJson2EverjustMcpLogSearchReadRequest
  property_count: 4
  slug: everjust-app-post-json2-everjust-mcp-log-search-read-request
jsonld:
- class_count: 7
  name: Everjust App Context
  property_count: 13
  slug: everjust-app-context
layout: provider
modified: '2026-11-07'
name: EVERJUST.APP
nav: Providers
network: true
overview: 'EVERJUST.APP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Invoicing, Project, Payroll, and Workspace.


  The EVERJUST.APP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EVERJUST.APP''s developer surface includes authentication, API reference, engineering blog, documentation, getting-started guide, pricing, signup flow, and 19 more developer resources.'
plans:
- name: EVERJUST.APP Plans Pricing
  plan_count: 3
  slug: everjust-app-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: EVERJUST.APP Rate Limits
  slug: everjust-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: EVERJUST.APP API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: everjust-app-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.48
      facet: regulatory
      mean: 18.8
      score: 28.7
      weight: 0.15
    base: 41.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EVERJUST.APP Authentication
  slug: everjust-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EVERJUST.APP Domain Security
  slug: everjust-app-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: EVERJUST.APP Vulnerability Disclosure
  slug: everjust-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: everjust-app
tags:
- CRM
- Invoicing
- Project
- Payroll
- Workspace
website: https://everjust.app/
---
