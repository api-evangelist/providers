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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Rightfoot Agentic Access
  operation_count: 22
  slug: rightfoot-agentic-access
  summary_line: 22 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rightfoot.com
  baseurl_source: declared
  description: '**General Availability** indicates that the endpoint is production-ready.'
  name: Rightfoot General Availability API
  slug: rightfoot-general-availability-api
- baseURL: https://api.rightfoot.com
  baseurl_source: declared
  description: '**In Development** indicates that the endpoint is currently being built and will be available in an upcoming release.'
  name: Rightfoot In Development API
  slug: rightfoot-in-development-api
artifact_total: 16
asyncapis:
- description: ''
  name: Rightfoot Webhooks
  slug: rightfoot-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rightfoot/agentic-access/rightfoot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rightfoot-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/rules/rightfoot-rules.yml
  title: ''
  type: Spectral
  url: rules/rightfoot-rules.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/json-ld/rightfoot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rightfoot-context.jsonld
- group: design
  href: https://artifacts.apis.io/rightfoot/vocabulary/rightfoot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rightfoot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rightfoot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/asyncapi/rightfoot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rightfoot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/data-model/rightfoot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rightfoot-data-model.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/conventions/rightfoot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rightfoot-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rightfoot/authentication/rightfoot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rightfoot-authentication.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/errors/rightfoot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rightfoot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rightfoot/conformance/rightfoot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rightfoot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rightfoot/llms/rightfoot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightfoot-llms.txt
- group: other
  href: https://artifacts.apis.io/rightfoot/a2a/rightfoot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rightfoot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rightfoot/well-known/rightfoot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rightfoot-well-known.yml
- group: other
  href: https://artifacts.apis.io/rightfoot/hosts/rightfoot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rightfoot-hosts.yml
- group: other
  href: https://artifacts.apis.io/rightfoot/vendors/rightfoot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rightfoot-vendors.yml
- group: build
  href: https://artifacts.apis.io/rightfoot/packages/rightfoot-packages.yml
  title: ''
  type: SDKs
  url: packages/rightfoot-packages.yml
- group: build
  href: https://artifacts.apis.io/rightfoot/packages/rightfoot-packages.yml
  title: ''
  type: Packages
  url: packages/rightfoot-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightfoot.com/policies/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rightfoot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightfoot.com/policies/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rightfoot.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rightfoot.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rightfoot.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/rightfoot/security/rightfoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightfoot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rightfoot.com
created: '2026-12-20'
description: Rightfoot provides payments intelligence for lenders, offering real‑time bank and debit‑card data to time payments accurately. Their platform delivers balance checks, failed‑payment recovery, and monthly balance reports without requiring customer logins, using credential‑less access and SOC 2 compliance. By aggregating data from over 100 M U.S. accounts, Rightfoot helps lenders reduce fees, recover lost funds, and improve cash‑flow management.
image: https://www.rightfoot.com/img/share.png
json_schemas:
- name: Authorizer
  property_count: 8
  slug: rightfoot-authorizer
- name: ChargeSettingsResponse
  property_count: 6
  slug: rightfoot-charge-settings-response
- name: PaymentConnectionCreateRequest
  property_count: 7
  slug: rightfoot-payment-connection-create-request
- name: PaymentConnectionUpdateRequest
  property_count: 5
  slug: rightfoot-payment-connection-update-request
- name: PaymentResultsUploadResponse
  property_count: 8
  slug: rightfoot-payment-results-upload-response
- name: ScheduledBalanceRequest
  property_count: 7
  slug: rightfoot-scheduled-balance-request
jsonld:
- class_count: 41
  name: Rightfoot Context
  property_count: 119
  slug: rightfoot-context
layout: provider
modified: '2026-12-20'
name: Rightfoot
nav: Providers
network: true
overview: 'Rightfoot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: General Availability API and In Development API. Tagged areas include Company, Fintech, Payments, Lender Tools, and Real-Time Data.


  The Rightfoot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rightfoot''s developer surface includes authentication, getting-started guide, documentation, API reference, and 22 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Rightfoot API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 11
  slug: rightfoot-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Rightfoot Authentication
  slug: rightfoot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rightfoot Domain Security
  slug: rightfoot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: rightfoot-manage-payment-policy
  slug: rightfoot-manage-payment-policy
  url: https://artifacts.apis.io/rightfoot/skills/rightfoot-manage-payment-policy.md
- name: rightfoot-submit-balance-and-retrieve
  slug: rightfoot-submit-balance-and-retrieve
  url: https://artifacts.apis.io/rightfoot/skills/rightfoot-submit-balance-and-retrieve.md
slug: rightfoot
tags:
- Company
- Fintech
- Payments
- Lender Tools
- Real-Time Data
website: https://www.rightfoot.com
---
