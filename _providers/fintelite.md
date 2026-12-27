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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fintelite Agentic Access
  operation_count: 55
  slug: fintelite-agentic-access
  summary_line: 55 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: The current user's own profile, including credit usage, group credit balance, and usage limit
  name: Fintelite Account API
  slug: fintelite-account-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Bank statement OCR extraction, review, and financial analytics
  name: Fintelite Bank Statement Analysis API
  slug: fintelite-bank-statement-analysis-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Folder management for organizing verifications
  name: Fintelite Folders API
  slug: fintelite-folders-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: The Forms API from Fintelite, for forms.
  name: Fintelite Forms API
  slug: fintelite-forms-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Health check endpoints
  name: Fintelite Health API
  slug: fintelite-health-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Verification service operations
  name: Fintelite Services API
  slug: fintelite-services-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Verification template management
  name: Fintelite Templates API
  slug: fintelite-templates-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: File upload operations
  name: Fintelite Upload API
  slug: fintelite-upload-api
- baseURL: https://api.anycheck.ai
  baseurl_source: declared
  description: Document verification operations
  name: Fintelite Verifications API
  slug: fintelite-verifications-api
artifact_total: 25
asyncapis:
- description: ''
  name: Fintelite Webhooks
  slug: fintelite-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fintelite/agentic-access/fintelite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fintelite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fintelite/plans/fintelite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fintelite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fintelite/rules/fintelite-rules.yml
  title: ''
  type: Spectral
  url: rules/fintelite-rules.yml
- group: design
  href: https://artifacts.apis.io/fintelite/json-ld/fintelite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintelite-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintelite/vocabulary/fintelite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintelite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fintelite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fintelite/asyncapi/fintelite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fintelite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fintelite/data-model/fintelite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintelite-data-model.yml
- group: design
  href: https://artifacts.apis.io/fintelite/conventions/fintelite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fintelite-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fintelite/authentication/fintelite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintelite-authentication.yml
- group: design
  href: https://artifacts.apis.io/fintelite/errors/fintelite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintelite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fintelite/conformance/fintelite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintelite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintelite/llms/fintelite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintelite-llms.txt
- group: agent
  href: https://artifacts.apis.io/fintelite/well-known/fintelite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintelite-well-known.yml
- group: other
  href: https://artifacts.apis.io/fintelite/hosts/fintelite-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fintelite-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintelite/vendors/fintelite-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fintelite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fintelite.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fintelite.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://fintelite.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.fintelite.ai/login/
- group: company
  title: ''
  type: Blog
  url: https://fintelite.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anycheck.ai/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fintelite.ai/
- group: auth
  href: https://artifacts.apis.io/fintelite/security/fintelite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintelite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintelite.ai
created: '2026-12-16'
description: Fintelite AI provides document intelligence solutions that automate the extraction, verification, and routing of business documents using artificial intelligence. Their platform, AnyCheck, helps organizations reduce manual data entry, improve compliance, and accelerate workflows across industries such as finance, retail, and KYC. By handling repetitive paperwork, Fintelite enables teams to focus on higher‑value tasks while ensuring accurate document processing.
json_schemas:
- name: BankStatementOCRData
  property_count: 3
  slug: fintelite-bank-statement-ocrdata
- name: BSAAccountSummary
  property_count: 20
  slug: fintelite-bsaaccount-summary
- name: BSAHeader
  property_count: 46
  slug: fintelite-bsaheader
- name: BSAItemLine
  property_count: 17
  slug: fintelite-bsaitem-line
- name: BSATransaction
  property_count: 27
  slug: fintelite-bsatransaction
- name: Verification
  property_count: 26
  slug: fintelite-verification
jsonld:
- class_count: 35
  name: Fintelite Context
  property_count: 197
  slug: fintelite-context
layout: provider
modified: '2026-12-16'
name: Fintelite
nav: Providers
network: true
overview: 'Fintelite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Bank Statement Analysis API, Folders API, and 6 more. Tagged areas include Company, Artificial Intelligence, Document Intelligence, Automation, and Fintech.


  The Fintelite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fintelite''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Fintelite Plans Pricing
  plan_count: 3
  slug: fintelite-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Fintelite API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 8
  slug: fintelite-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.8
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 36.6
    discoverability: 69.6
    operational_transparency: 7.1
  previous_composite: 18.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fintelite Authentication
  slug: fintelite-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fintelite Domain Security
  slug: fintelite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: fintelite-create-manage-template
  slug: fintelite-create-manage-template
  url: https://artifacts.apis.io/fintelite/skills/fintelite-create-manage-template.md
- name: fintelite-list-group-folder-results
  slug: fintelite-list-group-folder-results
  url: https://artifacts.apis.io/fintelite/skills/fintelite-list-group-folder-results.md
- name: fintelite-verification-workflow
  slug: fintelite-verification-workflow
  url: https://artifacts.apis.io/fintelite/skills/fintelite-verification-workflow.md
slug: fintelite
tags:
- Company
- Artificial Intelligence
- Document Intelligence
- Automation
- Fintech
website: https://fintelite.ai
---
