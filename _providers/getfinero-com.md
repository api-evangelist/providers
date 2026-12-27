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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Finero Agentic Access
  operation_count: 29
  slug: getfinero-com-agentic-access
  summary_line: 29 operations · 10 acting
api_count: 1
apis:
- description: Tenant-scoped public API for Finero AR / cash-flow automation.
  name: Finero Public API
  slug: finero-public-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Aging API from Finero — 3 operation(s) for aging.
  name: Finero Aging API
  slug: getfinero-com-aging-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The API context API from Finero — 1 operation(s) for api context.
  name: Finero API context API
  slug: getfinero-com-api-context-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The ERP sync API from Finero — 6 operation(s) for erp sync.
  name: Finero ERP sync API
  slug: getfinero-com-erp-sync-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Integrations API from Finero — 1 operation(s) for integrations.
  name: Finero Integrations API
  slug: getfinero-com-integrations-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Invoices API from Finero — 3 operation(s) for invoices.
  name: Finero Invoices API
  slug: getfinero-com-invoices-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Payment links API from Finero — 4 operation(s) for payment links.
  name: Finero Payment links API
  slug: getfinero-com-payment-links-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Payments API from Finero — 3 operation(s) for payments.
  name: Finero Payments API
  slug: getfinero-com-payments-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Scheduler API from Finero — 2 operation(s) for scheduler.
  name: Finero Scheduler API
  slug: getfinero-com-scheduler-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Tasks API from Finero — 2 operation(s) for tasks.
  name: Finero Tasks API
  slug: getfinero-com-tasks-api
- baseURL: https://api.getfinero.com/functions/v1/api
  baseurl_source: declared
  description: The Workflows API from Finero — 2 operation(s) for workflows.
  name: Finero Workflows API
  slug: getfinero-com-workflows-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/getfinero-com/capabilities/getfinero-com-capability-edges.yml
  title: Finero Business Capability Map
  type: CapabilityMap
  url: capabilities/getfinero-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getfinero-com/agentic-access/getfinero-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getfinero-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getfinero-com/plans/getfinero-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfinero-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/rules/getfinero-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getfinero-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/json-ld/getfinero-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getfinero-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getfinero-com/vocabulary/getfinero-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getfinero-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getfinero-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/data-model/getfinero-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getfinero-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/conventions/getfinero-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getfinero-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/conventions/getfinero-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getfinero-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getfinero.com/security
- group: design
  href: https://artifacts.apis.io/getfinero-com/errors/getfinero-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getfinero-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getfinero-com/conformance/getfinero-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getfinero-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getfinero-com/llms/getfinero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfinero-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getfinero-com/well-known/getfinero-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getfinero-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getfinero-com/well-known/getfinero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfinero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfinero-com/hosts/getfinero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfinero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfinero-com/vendors/getfinero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfinero-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.getfinero.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://getfinero.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfinero.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/getfinero-com/authentication/getfinero-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getfinero-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getfinero-com/security/getfinero-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getfinero-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getfinero-com/security/getfinero-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getfinero-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getfinero-com/security/getfinero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfinero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfinero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getfinero.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getfinero.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://getfinero.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://getfinero.com/demo
- group: operate
  title: ''
  type: Support
  url: https://getfinero.com/contact
created: '2026-11-09'
description: Finero provides an autonomous B2B payment collection platform that integrates with major ERP systems and payment processors. It automates invoice delivery, payment reminders, and cash application, reducing days sales outstanding and manual effort for finance teams. The solution supports integrations with NetSuite, SAP, Oracle, QuickBooks, Xero, and multiple payment gateways, offering a unified workflow from invoicing to reconciliation.
image: https://getfinero.com/assets/og/og-default.jpg
jsonld:
- class_count: 1
  name: Getfinero Com Context
  property_count: 1
  slug: getfinero-com-context
layout: provider
modified: '2026-11-09'
name: Finero
nav: Providers
network: true
overview: 'Finero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Aging API, API context API, ERP sync API, and 8 more. Tagged areas include Fintech, B2B, Payments, Automation, and ERP.


  The Finero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finero''s developer surface includes authentication, documentation, pricing, getting-started guide, support, and 26 more developer resources.'
plans:
- name: Finero Plans Pricing
  plan_count: 1
  slug: getfinero-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Finero API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: getfinero-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getfinero-com/getfinero-com-2026-12-08T212046.png
security:
- kind: authentication
  name: Finero Authentication
  slug: getfinero-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Finero Domain Security
  slug: getfinero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Finero Vulnerability Disclosure
  slug: getfinero-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Finero Trust Center
  slug: getfinero-com-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: getfinero-com-create-payment-link
  slug: getfinero-com-create-payment-link
  url: https://artifacts.apis.io/getfinero-com/skills/getfinero-com-create-payment-link.md
- name: getfinero-com-erp-sync
  slug: getfinero-com-erp-sync
  url: https://artifacts.apis.io/getfinero-com/skills/getfinero-com-erp-sync.md
- name: getfinero-com-list-and-dismiss-tasks
  slug: getfinero-com-list-and-dismiss-tasks
  url: https://artifacts.apis.io/getfinero-com/skills/getfinero-com-list-and-dismiss-tasks.md
- name: getfinero-com-payments-to-erp
  slug: getfinero-com-payments-to-erp
  url: https://artifacts.apis.io/getfinero-com/skills/getfinero-com-payments-to-erp.md
slug: getfinero-com
tags:
- Fintech
- B2B
- Payments
- Automation
- ERP
website: https://getfinero.com/
---
