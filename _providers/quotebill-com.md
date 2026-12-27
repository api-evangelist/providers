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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: QuoteBill Agentic Access
  operation_count: 7
  slug: quotebill-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://quotebill.com/functions/v1/api
  baseurl_source: declared
  description: The key.
  name: QuoteBill Account API
  slug: quotebill-com-account-api
- baseURL: https://quotebill.com/functions/v1/api
  baseurl_source: declared
  description: Figures worked out as a document's are, saved nowhere.
  name: QuoteBill Calculation API
  slug: quotebill-com-calculation-api
- baseURL: https://quotebill.com/functions/v1/api
  baseurl_source: declared
  description: 'What the site publishes: kinds, templates, countries and their tax rates.'
  name: QuoteBill Catalogue API
  slug: quotebill-com-catalogue-api
- baseURL: https://quotebill.com/functions/v1/api
  baseurl_source: declared
  description: The member's own documents.
  name: QuoteBill Documents API
  slug: quotebill-com-documents-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/quotebill-com/agentic-access/quotebill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quotebill-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quotebill-com/plans/quotebill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotebill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/rules/quotebill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/quotebill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/json-ld/quotebill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quotebill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/quotebill-com/vocabulary/quotebill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quotebill-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quotebill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/data-model/quotebill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotebill-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quotebill-com/changelog/quotebill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quotebill-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/conventions/quotebill-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quotebill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/conventions/quotebill-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quotebill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/errors/quotebill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quotebill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quotebill-com/conformance/quotebill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotebill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quotebill-com/llms/quotebill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotebill-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/quotebill-com/well-known/quotebill-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotebill-com-security.txt
- group: agent
  href: https://artifacts.apis.io/quotebill-com/well-known/quotebill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quotebill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/quotebill-com/hosts/quotebill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quotebill-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://quotebill.com/en/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://quotebill.com/en/whats-new/
- group: auth
  href: https://artifacts.apis.io/quotebill-com/authentication/quotebill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quotebill-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quotebill-com/security/quotebill-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quotebill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quotebill-com/security/quotebill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotebill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quotebill.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quotebill.com/en/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://quotebill.com/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://quotebill.com/en/developers/integrations/
- group: start
  title: ''
  type: GettingStarted
  url: https://quotebill.com/en/
- group: operate
  title: ''
  type: Support
  url: https://quotebill.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quotebill.com/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quotebill.com/en/terms/
created: '2026-11-22'
description: QuoteBill provides a free online platform for generating invoices, quotations, and a wide range of business documents such as contracts, receipts, purchase orders, and more. Users can create, customize, and download templates in PDF, Word, or Excel formats without needing an account, while also offering e‑contract signing via secure links. The service includes VAT/GST calculators, currency conversion tools, AI‑assisted quotation generation, and embeddable widgets for integration into other software. It targets freelancers, small businesses, and accountants looking to automate document workflows.
image: https://quotebill.com/images/og/home-en.png
json_schemas:
- name: CalculateRequest
  property_count: 14
  slug: quotebill-com-calculate-request
- name: Calculation
  property_count: 12
  slug: quotebill-com-calculation
- name: DocumentCreated
  property_count: 4
  slug: quotebill-com-document-created
- name: DocumentRequest
  property_count: 14
  slug: quotebill-com-document-request
- name: Document
  property_count: 18
  slug: quotebill-com-document
- name: Templates
  property_count: 2
  slug: quotebill-com-templates
jsonld:
- class_count: 16
  name: Quotebill Com Context
  property_count: 58
  slug: quotebill-com-context
layout: provider
modified: '2026-11-22'
name: QuoteBill
nav: Providers
network: true
overview: 'QuoteBill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Calculation API, Catalogue API, and 1 more. Tagged areas include Invoicing, Quotations, Templates, Freelancers, and Accountants.


  The QuoteBill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuoteBill''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, and 23 more developer resources.'
plans:
- name: QuoteBill Plans Pricing
  plan_count: 3
  slug: quotebill-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: QuoteBill API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: quotebill-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.43
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QuoteBill Authentication
  slug: quotebill-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QuoteBill Domain Security
  slug: quotebill-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: QuoteBill Vulnerability Disclosure
  slug: quotebill-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: quotebill-com-create-and-retrieve-document
  slug: quotebill-com-create-and-retrieve-document
  url: https://artifacts.apis.io/quotebill-com/skills/quotebill-com-create-and-retrieve-document.md
slug: quotebill-com
tags:
- Invoicing
- Quotations
- Templates
- Freelancers
- Accountants
website: https://quotebill.com/
---
