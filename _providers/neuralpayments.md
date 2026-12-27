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
    agent_skills: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Neural Payments Agentic Access
  operation_count: 30
  slug: neuralpayments-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to a Mobile Banking User's bank accounts
  name: Neural Payments Account API
  slug: neuralpayments-account-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to a Mobile Banking User's bank cards
  name: Neural Payments Card API
  slug: neuralpayments-card-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: UI customization and P2P configuration specific to a Financial Institution
  name: Neural Payments Fi UI Customization API
  slug: neuralpayments-fiuicustomization-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Phone numbers and emails associated with the Mobile Banking User
  name: Neural Payments Identifier API
  slug: neuralpayments-identifier-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to a Mobile Banking User's notifications
  name: Neural Payments Notification API
  slug: neuralpayments-notification-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: '**BETA.** Lets a Mobile Banking User ask someone else to pay them. These endpoints are in beta and may change without notice.'
  name: Neural Payments Request for Pay API
  slug: neuralpayments-request-for-pay-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to scheduled and recurring transfers
  name: Neural Payments Scheduler API
  slug: neuralpayments-scheduler-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to initiating and destroying sessions
  name: Neural Payments Session API
  slug: neuralpayments-session-api
- baseURL: https://api.neuralpayments.com/v1
  baseurl_source: declared
  description: Resources specific to a Mobile Banking User's transfers
  name: Neural Payments Transfer API
  slug: neuralpayments-transfer-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/neuralpayments/agentic-access/neuralpayments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuralpayments-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neuralpayments/rules/neuralpayments-rules.yml
  title: ''
  type: Spectral
  url: rules/neuralpayments-rules.yml
- group: design
  href: https://artifacts.apis.io/neuralpayments/json-ld/neuralpayments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neuralpayments-context.jsonld
- group: design
  href: https://artifacts.apis.io/neuralpayments/vocabulary/neuralpayments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuralpayments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neuralpayments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neuralpayments/data-model/neuralpayments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuralpayments-data-model.yml
- group: operate
  href: https://artifacts.apis.io/neuralpayments/changelog/neuralpayments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neuralpayments-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neuralpayments.com/
- group: design
  href: https://artifacts.apis.io/neuralpayments/errors/neuralpayments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neuralpayments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neuralpayments/conformance/neuralpayments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuralpayments-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuralpayments/llms/neuralpayments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuralpayments-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://neuralpayments.com:443/whats-new
- group: auth
  href: https://artifacts.apis.io/neuralpayments/authentication/neuralpayments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuralpayments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/neuralpayments/security/neuralpayments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neuralpayments-trust-center.yml
- group: other
  href: https://artifacts.apis.io/neuralpayments/vendors/neuralpayments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuralpayments-vendors.yml
- group: other
  href: https://artifacts.apis.io/neuralpayments/hosts/neuralpayments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuralpayments-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.neuralpayments.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.neuralpayments.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.neuralpayments.com
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.neuralpayments.com
- group: company
  title: ''
  type: Blog
  url: https://neuralpayments.com:443/blog
- group: company
  title: ''
  type: Newsroom
  url: https://neuralpayments.com:443/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuralpayments.com:443/privacy-policy
- group: auth
  href: https://artifacts.apis.io/neuralpayments/security/neuralpayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuralpayments-domain-security.yml
coverage:
  checked: '2026-12-16'
  detail: Main website renders content via JavaScript, preventing automated discovery of API specifications.
  evidence:
  - status: 200
    url: https://neuralpayments.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Neural Payments provides a future‑proof payments platform for banks and credit unions, offering ACH, RTP, FedNow, debit‑card networks and digital wallets. The service enables instant disbursements, P2P transfers, fraud‑rules engine, account funding via debit cards, and a unified Payments Hub that integrates multiple rails. It targets financial institutions seeking scalable, compliant, and secure payment solutions with real‑time processing and extensive integration options.
image: https://neuralpayments.com/og-default.jpg
json_schemas:
- name: ApiExistingOutgoingTransfer
  property_count: 10
  slug: neuralpayments-api-existing-outgoing-transfer
- name: CreateSchedule
  property_count: 8
  slug: neuralpayments-create-schedule
- name: CreateTransferRequestBody
  property_count: 9
  slug: neuralpayments-create-transfer-request-body
- name: ExistingBranding
  property_count: 24
  slug: neuralpayments-existing-branding
- name: ExistingCustomization
  property_count: 26
  slug: neuralpayments-existing-customization
- name: Schedule
  property_count: 11
  slug: neuralpayments-schedule
jsonld:
- class_count: 37
  name: Neuralpayments Context
  property_count: 123
  slug: neuralpayments-context
layout: provider
modified: '2026-12-16'
name: Neural Payments
nav: Providers
network: true
overview: 'Neural Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Card API, Fi UI Customization API, and 6 more. Tagged areas include Payments, Banking, Fintech, ACH, and RTP.


  The Neural Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neural Payments'' developer surface includes changelog, authentication, documentation, API reference, engineering blog, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Neural Payments API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: neuralpayments-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Neural Payments Authentication
  slug: neuralpayments-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Neural Payments Domain Security
  slug: neuralpayments-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Neural Payments Trust Center
  slug: neuralpayments-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: neuralpayments-create-and-destroy-session
  slug: neuralpayments-create-and-destroy-session
  url: https://artifacts.apis.io/neuralpayments/skills/neuralpayments-create-and-destroy-session.md
- name: neuralpayments-create-and-get-transfer
  slug: neuralpayments-create-and-get-transfer
  url: https://artifacts.apis.io/neuralpayments/skills/neuralpayments-create-and-get-transfer.md
- name: neuralpayments-request-for-pay
  slug: neuralpayments-request-for-pay
  url: https://artifacts.apis.io/neuralpayments/skills/neuralpayments-request-for-pay.md
slug: neuralpayments
tags:
- Payments
- Banking
- Fintech
- ACH
- RTP
website: https://www.neuralpayments.com
---
