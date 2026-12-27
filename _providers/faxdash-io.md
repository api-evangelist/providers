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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for sending, receiving, and managing faxes, contacts, numbers, and webhooks.
  name: FaxDash API
  slug: faxdash-api
- baseURL: https://api.faxdash.io
  baseurl_source: declared
  description: The FaxDash REST API sends faxes and reads your fax history, inbox, contacts, credits, numbers and audit log, and manages your webhook endpoints. It is the same API the FaxDash app and dashboard use.
  name: FaxDash API API
  slug: faxdash-api-api
artifact_total: 20
asyncapis:
- description: ''
  name: Faxdash Io Webhooks
  slug: faxdash-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/faxdash-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://faxdash.io/trust
- group: auth
  href: https://artifacts.apis.io/faxdash-io/security/faxdash-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/faxdash-io-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/faxdash-io/plans/faxdash-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faxdash-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/rules/faxdash-io-rules.yml
  title: ''
  type: Spectral
  url: rules/faxdash-io-rules.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/json-ld/faxdash-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faxdash-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/faxdash-io/vocabulary/faxdash-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faxdash-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/asyncapi/faxdash-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/faxdash-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/data-model/faxdash-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faxdash-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/faxdash-io/changelog/faxdash-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/faxdash-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/conventions/faxdash-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/faxdash-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/conventions/faxdash-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faxdash-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/faxdash-io/security/faxdash-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/faxdash-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faxdash-io/authentication/faxdash-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faxdash-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/errors/faxdash-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faxdash-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/faxdash-io/conformance/faxdash-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faxdash-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faxdash-io/llms/faxdash-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxdash-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/faxdash-io/well-known/faxdash-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faxdash-io-security.txt
- group: agent
  href: https://artifacts.apis.io/faxdash-io/well-known/faxdash-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxdash-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxdash-io/hosts/faxdash-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxdash-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxdash-io/vendors/faxdash-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxdash-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faxdash.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://faxdash.io/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faxdash.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://faxdash.io/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://faxdash.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://faxdash.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://faxdash.io/help/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.faxdash.io</p
- group: auth
  href: https://artifacts.apis.io/faxdash-io/security/faxdash-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faxdash-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faxdash-io/security/faxdash-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxdash-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxdash.io
- group: docs
  title: ''
  type: Documentation
  url: https://faxdash.io/docs/api/
created: '2026-12-09'
description: FaxDash provides an online fax service that lets users send and receive faxes via web, mobile apps, email, or AI assistants. Users can purchase fax numbers, buy credits at $0.07 per page, or subscribe for monthly plans starting at $3.99. The platform supports scanning, enhancing, signing documents, and integrates with AI tools for automated fax handling. It offers a REST API for programmatic fax sending, inbox management, contacts, credit balance, and audit logs, enabling developers to embed fax capabilities into applications.
image: https://faxdash.io/og.png
json_schemas:
- name: AuditEntry
  property_count: 11
  slug: faxdash-io-audit-entry
- name: CreditBalance
  property_count: 12
  slug: faxdash-io-credit-balance
- name: Document
  property_count: 8
  slug: faxdash-io-document
- name: FaxNumber
  property_count: 12
  slug: faxdash-io-fax-number
- name: Fax
  property_count: 35
  slug: faxdash-io-fax
- name: InboxItem
  property_count: 13
  slug: faxdash-io-inbox-item
jsonld:
- class_count: 13
  name: Faxdash Io Context
  property_count: 97
  slug: faxdash-io-context
layout: provider
modified: '2026-12-09'
name: FaxDash
nav: Providers
network: true
overview: 'FaxDash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Fax, Communications, Software-as-a-Service, Mobile, and Online Fax.


  The FaxDash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FaxDash''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: FaxDash Plans Pricing
  plan_count: 5
  slug: faxdash-io-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: FaxDash API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 6
  slug: faxdash-io-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 58.5
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FaxDash Authentication
  slug: faxdash-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FaxDash Domain Security
  slug: faxdash-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FaxDash Vulnerability Disclosure
  slug: faxdash-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FaxDash Trust Center
  slug: faxdash-io-trust-center
  summary_line: HIPAA, GDPR
skill_count: 4
skills:
- name: faxdash-io-documents-workflow
  slug: faxdash-io-documents-workflow
  url: https://artifacts.apis.io/faxdash-io/skills/faxdash-io-documents-workflow.md
- name: faxdash-io-manage-contacts
  slug: faxdash-io-manage-contacts
  url: https://artifacts.apis.io/faxdash-io/skills/faxdash-io-manage-contacts.md
- name: faxdash-io-manage-webhooks
  slug: faxdash-io-manage-webhooks
  url: https://artifacts.apis.io/faxdash-io/skills/faxdash-io-manage-webhooks.md
- name: faxdash-io-send-fax
  slug: faxdash-io-send-fax
  url: https://artifacts.apis.io/faxdash-io/skills/faxdash-io-send-fax.md
slug: faxdash-io
tags:
- Fax
- Communications
- Software-as-a-Service
- Mobile
- Online Fax
- Fax Service
- HIPAA Compliance
website: https://faxdash.io
---
