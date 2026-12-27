---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Physical postal mail API for AI agents and software workflows. Send letters, postcards, and manage virtual mailbox.
  name: Mailbox.bot API
  slug: mailboxbot-api
- baseURL: https://mailbox.bot/api
  baseurl_source: declared
  description: The physical postal mail API for AI agents and software workflows. Send letters, certified postal mail, postcards, notices, and documents from code. Forward scans, photos, PDFs, virtual mailbox notice
  name: mailbox.bot API API
  slug: mailbox-bot-api-api
artifact_total: 16
asyncapis:
- description: ''
  name: Mailbox Bot Webhooks
  slug: mailbox-bot-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mailbox-bot/plans/mailbox-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailbox-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/rules/mailbox-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/mailbox-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/json-ld/mailbox-bot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailbox-bot-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailbox-bot/vocabulary/mailbox-bot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailbox-bot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/asyncapi/mailbox-bot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailbox-bot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/data-model/mailbox-bot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailbox-bot-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/conventions/mailbox-bot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailbox-bot-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/conventions/mailbox-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailbox-bot-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mailbox.bot/
- group: auth
  title: ''
  type: Security
  url: https://mailbox.bot/security.md
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/authentication/mailbox-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailbox-bot-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/errors/mailbox-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailbox-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailbox-bot/conformance/mailbox-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailbox-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailbox-bot/llms/mailbox-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailbox-bot-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/well-known/mailbox-bot-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailbox-bot-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/well-known/mailbox-bot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailbox-bot-security.txt
- group: agent
  href: https://artifacts.apis.io/mailbox-bot/well-known/mailbox-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailbox-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailbox-bot/hosts/mailbox-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailbox-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailbox-bot/vendors/mailbox-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailbox-bot-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mailbox.bot/dashboard/webhooks
- group: start
  title: ''
  type: Login
  url: https://mailbox.bot/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/security
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/security/mailbox-bot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailbox-bot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/security/mailbox-bot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailbox-bot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailbox-bot/security/mailbox-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailbox-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailbox.bot/
- group: docs
  title: ''
  type: Documentation
  url: https://mailbox.bot/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://mailbox.bot/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mailbox.bot/about
- group: operate
  title: ''
  type: Support
  url: https://mailbox.bot/contact
- group: company
  title: ''
  type: Blog
  url: https://mailbox.bot/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailbox.bot/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailbox.bot/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailbox.bot/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mailbox-bot/workspace
created: '2026-11-17'
description: Mailbox.bot provides a programmable mailing address service for AI agents, allowing them to receive physical mail, send letters and postcards via API, and manage a secure document vault. The platform offers outbound mail APIs, batch mailing, agent email inboxes, and integrates with popular AI frameworks. It targets use cases such as legal notice automation, debt collection, insurance disputes, and government filings, delivering a real street address for AI-driven correspondence.
image: https://mailbox.bot/agent-logistics.jpg
json_schemas:
- name: AgentInboxContext
  property_count: 12
  slug: mailbox-bot-agent-inbox-context
- name: CustomWebhookDeliveries
  property_count: 1
  slug: mailbox-bot-custom-webhook-deliveries
- name: InboundListItemsResponse
  property_count: 4
  slug: mailbox-bot-inbound-list-items-response
- name: InboundPlanResponse
  property_count: 2
  slug: mailbox-bot-inbound-plan-response
- name: InboundSandboxItemDetailResponse
  property_count: 2
  slug: mailbox-bot-inbound-sandbox-item-detail-response
- name: ManagedDocumentSourcesResponse
  property_count: 9
  slug: mailbox-bot-managed-document-sources-response
jsonld:
- class_count: 120
  name: Mailbox Bot Context
  property_count: 389
  slug: mailbox-bot-context
layout: provider
modified: '2026-11-17'
name: Mailbox.bot
nav: Providers
network: true
overview: 'Mailbox.bot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Mail, Automation, and Postal.


  The Mailbox.bot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mailbox.bot''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Mailbox.bot Plans Pricing
  plan_count: 3
  slug: mailbox-bot-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Mailbox.bot API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 12
  slug: mailbox-bot-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailbox-bot/mailbox-bot-2026-12-08T225753.png
security:
- kind: authentication
  name: Mailbox.bot Authentication
  slug: mailbox-bot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mailbox.bot Domain Security
  slug: mailbox-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mailbox.bot Vulnerability Disclosure
  slug: mailbox-bot-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mailbox.bot Trust Center
  slug: mailbox-bot-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA
slug: mailbox-bot
tags:
- Company
- Artificial Intelligence
- Mail
- Automation
- Postal
website: https://mailbox.bot/
---
