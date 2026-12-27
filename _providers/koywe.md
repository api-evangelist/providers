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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 4
  name: Koywe Agentic Access
  operation_count: 159
  slug: koywe-agentic-access
  summary_line: 159 operations · 85 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.koywe.com
  baseurl_source: declared
  description: Unified API for LATAM cross-border payments, payouts, invoicing, and treasury operations.
  name: Koywe Financial API
  slug: koywe-financial-api
artifact_total: 19
asyncapis:
- description: ''
  name: Koywe Webhooks
  slug: koywe-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/koywe/agentic-access/koywe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/koywe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/koywe/rules/koywe-rules.yml
  title: ''
  type: Spectral
  url: rules/koywe-rules.yml
- group: design
  href: https://artifacts.apis.io/koywe/json-ld/koywe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/koywe-context.jsonld
- group: design
  href: https://artifacts.apis.io/koywe/vocabulary/koywe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/koywe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/koywe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/koywe/asyncapi/koywe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/koywe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/koywe/data-model/koywe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koywe-data-model.yml
- group: build
  href: https://artifacts.apis.io/koywe/cli/koywe-cli.yml
  title: ''
  type: CLI
  url: cli/koywe-cli.yml
- group: operate
  href: https://artifacts.apis.io/koywe/changelog/koywe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koywe-changelog.yml
- group: start
  href: https://artifacts.apis.io/koywe/sandbox/koywe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/koywe-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.koywe.com/es/compliance
- group: auth
  href: https://artifacts.apis.io/koywe/authentication/koywe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koywe-authentication.yml
- group: design
  href: https://artifacts.apis.io/koywe/errors/koywe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koywe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koywe/conformance/koywe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koywe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/koywe/llms/koywe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koywe-llms.txt
- group: other
  href: https://artifacts.apis.io/koywe/hosts/koywe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/koywe-hosts.yml
- group: other
  href: https://artifacts.apis.io/koywe/vendors/koywe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/koywe-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.koywe.com/es/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.koywe.com/en/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.koywe.com/en/getting-started/credentials
- group: docs
  title: ''
  type: APIReference
  url: https://docs.koywe.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/koywe/security/koywe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/koywe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/koywe/security/koywe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koywe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koywe.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.koywe.com/
- group: company
  title: ''
  type: Blog
  url: https://www.koywe.com/es/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koywe.com/es/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koywe.com/es/legal/terms
created: '2026-12-20'
description: Koywe is a fintech platform offering international treasury solutions, enabling real‑time global payments, digital dollar products, and multi‑currency cash‑flow management for businesses across Latin America and beyond. The service integrates with global payment networks, custodians, and financial programs, providing instant cross‑border transfers, transparent fees, and regulatory compliance under local licenses.
image: https://www.koywe.com/og-image.png
json_schemas:
- name: BankAccountCreateDto
  property_count: 13
  slug: koywe-bank-account-create-dto
- name: ContactCreationDto
  property_count: 25
  slug: koywe-contact-creation-dto
- name: ContactUpdateDto
  property_count: 25
  slug: koywe-contact-update-dto
- name: OrderRequestDto
  property_count: 24
  slug: koywe-order-request-dto
- name: OrderResponseDto
  property_count: 35
  slug: koywe-order-response-dto
- name: OrganizationBalanceHistoryResponseDto
  property_count: 10
  slug: koywe-organization-balance-history-response-dto
jsonld:
- class_count: 120
  name: Koywe Context
  property_count: 267
  slug: koywe-context
layout: provider
modified: '2026-12-20'
name: Koywe
nav: Providers
network: true
overview: 'Koywe is listed with 1 API on the [APIs.io](https://apis.io/) network: Financial API. Tagged areas include Company, Fintech, Payments, and Treasury.


  The Koywe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Koywe''s developer surface includes CLI, changelog, sandbox, authentication, getting-started guide, API reference, documentation, and 21 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Koywe API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 11
  slug: koywe-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 19.5
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 65.9
    developer_ergonomics: 59.9
    discoverability: 66.1
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Koywe Authentication
  slug: koywe-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Koywe Domain Security
  slug: koywe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Koywe Trust Center
  slug: koywe-trust-center
  summary_line: ISO 27001
skill_count: 5
skills:
- name: koywe-create-and-confirm-order
  slug: koywe-create-and-confirm-order
  url: https://artifacts.apis.io/koywe/skills/koywe-create-and-confirm-order.md
- name: koywe-create-confirm-transfer-deal
  slug: koywe-create-confirm-transfer-deal
  url: https://artifacts.apis.io/koywe/skills/koywe-create-confirm-transfer-deal.md
- name: koywe-create-merchant
  slug: koywe-create-merchant
  url: https://artifacts.apis.io/koywe/skills/koywe-create-merchant.md
- name: koywe-manage-webhook-endpoint
  slug: koywe-manage-webhook-endpoint
  url: https://artifacts.apis.io/koywe/skills/koywe-manage-webhook-endpoint.md
- name: koywe-trigger-kyb-process
  slug: koywe-trigger-kyb-process
  url: https://artifacts.apis.io/koywe/skills/koywe-trigger-kyb-process.md
slug: koywe
tags:
- Company
- Fintech
- Payments
- Treasury
website: https://koywe.com
---
