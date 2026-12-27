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
  - sandbox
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Miden API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Miden API
  slug: miden-api
artifact_total: 8
asyncapis:
- description: ''
  name: Miden Webhooks
  slug: miden-webhooks
common:
- group: design
  href: https://artifacts.apis.io/miden/rules/miden-rules.yml
  title: ''
  type: Spectral
  url: rules/miden-rules.yml
- group: design
  href: https://artifacts.apis.io/miden/json-ld/miden-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/miden-context.jsonld
- group: design
  href: https://artifacts.apis.io/miden/vocabulary/miden-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/miden-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/miden/asyncapi/miden-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/miden-webhooks.yml
- group: design
  href: https://artifacts.apis.io/miden/data-model/miden-data-model.yml
  title: ''
  type: DataModel
  url: data-model/miden-data-model.yml
- group: start
  href: https://artifacts.apis.io/miden/sandbox/miden-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/miden-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/miden/authentication/miden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/miden-authentication.yml
- group: build
  href: https://artifacts.apis.io/miden/errors/miden-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/miden-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/miden/conformance/miden-conformance.yml
  title: ''
  type: Conformance
  url: conformance/miden-conformance.yml
- group: agent
  href: https://artifacts.apis.io/miden/llms/miden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miden-llms.txt
- group: other
  href: https://artifacts.apis.io/miden/hosts/miden-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/miden-hosts.yml
- group: other
  href: https://artifacts.apis.io/miden/vendors/miden-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/miden-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.miden.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miden.co/privacy-policy?section=privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Theneo-Inc
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.miden.co/category/release-notes
- group: company
  title: ''
  type: Blog
  url: https://blog.miden.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.miden.co/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.miden.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/webhooks/miden
- group: auth
  href: https://artifacts.apis.io/miden/security/miden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miden.co
coverage:
  checked: '2026-12-22'
  detail: The website returns HTML for typical OpenAPI URLs (e.g., /openapi.json) with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.miden.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Miden provides an integrated payment infrastructure platform for enterprises, enabling businesses to manage collections, payouts, card issuing, and treasury operations across Africa. The solution supports multi‑currency transactions, compliance with regional regulations, and offers APIs for seamless integration into existing systems. Founded with backing from Y‑Combinator, Miden aims to simplify financial workflows for large-scale enterprises operating in emerging markets.
json_schemas:
- name: PostApiV1ResendCardTransactionWebhookRequest
  property_count: 1
  slug: miden-post-api-v1-resend-card-transaction-webhook-request
- name: PostConnectTokenRequest
  property_count: 2
  slug: miden-post-connect-token-request
jsonld:
- class_count: 2
  name: Miden Context
  property_count: 3
  slug: miden-context
layout: provider
modified: '2026-12-21'
name: Miden
nav: Providers
network: true
overview: 'Miden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Africa, and Enterprise.


  The Miden catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Miden''s developer surface includes sandbox, authentication, support, changelog, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Miden API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: miden-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 55.8
    discoverability: 60.7
    operational_transparency: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Miden Authentication
  slug: miden-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Miden Domain Security
  slug: miden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: miden
tags:
- Company
- Payments
- Fintech
- Africa
- Enterprise
website: https://www.miden.co
---
