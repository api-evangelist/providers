---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: eSignSimple Agentic Access
  operation_count: 10
  slug: esignsimple-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://esignsimple.com
  baseurl_source: declared
  description: The Account API from eSignSimple — 1 operation(s) for account.
  name: eSignSimple Account API
  slug: esignsimple-com-account-api
- baseURL: https://esignsimple.com
  baseurl_source: declared
  description: The Documents API from eSignSimple — 4 operation(s) for documents.
  name: eSignSimple Documents API
  slug: esignsimple-com-documents-api
- baseURL: https://esignsimple.com
  baseurl_source: declared
  description: The Templates API from eSignSimple — 2 operation(s) for templates.
  name: eSignSimple Templates API
  slug: esignsimple-com-templates-api
- baseURL: https://esignsimple.com
  baseurl_source: declared
  description: Public, no key needed.
  name: eSignSimple Verification API
  slug: esignsimple-com-verification-api
artifact_total: 20
asyncapis:
- description: ''
  name: Esignsimple Com Webhooks
  slug: esignsimple-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/esignsimple-com/capabilities/esignsimple-com-capability-edges.yml
  title: eSignSimple Business Capability Map
  type: CapabilityMap
  url: capabilities/esignsimple-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/esignsimple-com/agentic-access/esignsimple-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esignsimple-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/esignsimple-com/plans/esignsimple-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esignsimple-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/esignsimple-com/rules/esignsimple-com-rules.yml
  title: ''
  type: Spectral
  url: rules/esignsimple-com-rules.yml
- group: design
  href: https://artifacts.apis.io/esignsimple-com/json-ld/esignsimple-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esignsimple-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/esignsimple-com/vocabulary/esignsimple-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esignsimple-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/esignsimple-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/esignsimple-com/asyncapi/esignsimple-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/esignsimple-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/esignsimple-com/data-model/esignsimple-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esignsimple-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://esignsimple.com/security
- group: design
  href: https://artifacts.apis.io/esignsimple-com/errors/esignsimple-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/esignsimple-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/esignsimple-com/conformance/esignsimple-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esignsimple-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esignsimple-com/llms/esignsimple-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esignsimple-com-llms.txt
- group: other
  href: https://artifacts.apis.io/esignsimple-com/hosts/esignsimple-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esignsimple-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/esignsimple-com/vendors/esignsimple-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esignsimple-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esignsimple.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://esignsimple.com/signup
- group: auth
  title: ''
  type: Security
  url: https://esignsimple.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esignsimple.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/esignsimple-com/authentication/esignsimple-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esignsimple-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/esignsimple-com/security/esignsimple-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/esignsimple-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/esignsimple-com/security/esignsimple-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esignsimple-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esignsimple.com
- group: docs
  title: ''
  type: Documentation
  url: https://esignsimple.com/developers
created: '2026-11-10'
description: eSignSimple provides an online eSignature platform allowing freelancers and small businesses to upload Word documents or PDFs, add signature fields, and send them for signing. Signers can complete documents without creating an account, and every transaction includes a full audit trail. The service offers free plans, bulk sending, templates, web forms, and an API for developers to integrate signing functionality into their applications. Features include document storage, customizable branding, and compliance with eSignature legality across multiple jurisdictions.
image: https://esignsimple.com/og?t=eSignSimple%20%E2%80%94%20Sign%20Docs%20%26%20PDFs%20Online
json_schemas:
- name: Account
  property_count: 6
  slug: esignsimple-com-account
- name: CreateDocumentData
  property_count: 6
  slug: esignsimple-com-create-document-data
- name: Document
  property_count: 13
  slug: esignsimple-com-document
- name: DocumentWithEvents
  property_count: 14
  slug: esignsimple-com-document-with-events
- name: SignerInput
  property_count: 2
  slug: esignsimple-com-signer-input
- name: Template
  property_count: 7
  slug: esignsimple-com-template
jsonld:
- class_count: 7
  name: Esignsimple Com Context
  property_count: 34
  slug: esignsimple-com-context
layout: provider
modified: '2026-11-10'
name: eSignSimple
nav: Providers
network: true
overview: 'eSignSimple publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Documents API, Templates API, and 1 more. Tagged areas include E-Signature, Templates, Bulk Sending, Web Forms, and ID Verification.


  The eSignSimple catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  eSignSimple''s developer surface includes signup flow, authentication, documentation, and 21 more developer resources.'
plans:
- name: eSignSimple Plans Pricing
  plan_count: 4
  slug: esignsimple-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: eSignSimple API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 1
  slug: esignsimple-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: eSignSimple Authentication
  slug: esignsimple-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: eSignSimple Domain Security
  slug: esignsimple-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: eSignSimple Trust Center
  slug: esignsimple-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: esignsimple-com-create-and-download-document
  slug: esignsimple-com-create-and-download-document
  url: https://artifacts.apis.io/esignsimple-com/skills/esignsimple-com-create-and-download-document.md
- name: esignsimple-com-send-template
  slug: esignsimple-com-send-template
  url: https://artifacts.apis.io/esignsimple-com/skills/esignsimple-com-send-template.md
slug: esignsimple-com
tags:
- E-Signature
- Templates
- Bulk Sending
- Web Forms
- ID Verification
website: https://esignsimple.com
---
