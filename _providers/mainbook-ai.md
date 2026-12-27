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
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MainBook Agentic Access
  operation_count: 11
  slug: mainbook-ai-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.mainbook.ai
  baseurl_source: declared
  description: The developer API from MainBook — 7 operation(s) for developer.
  name: MainBook Developer API
  slug: mainbook-ai-developer-api
- baseURL: https://api.mainbook.ai
  baseurl_source: declared
  description: The device-authorization API from MainBook — 1 operation(s) for device-authorization.
  name: MainBook Device Authorization API
  slug: mainbook-ai-device-authorization-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mainbook-ai/capabilities/mainbook-ai-capability-edges.yml
  title: MainBook Business Capability Map
  type: CapabilityMap
  url: capabilities/mainbook-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mainbook-ai/agentic-access/mainbook-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mainbook-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/rules/mainbook-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mainbook-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/json-ld/mainbook-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mainbook-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mainbook-ai/vocabulary/mainbook-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mainbook-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mainbook-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/data-model/mainbook-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mainbook-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/conventions/mainbook-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mainbook-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/conventions/mainbook-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mainbook-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/errors/mainbook-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mainbook-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mainbook-ai/conformance/mainbook-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mainbook-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mainbook-ai/llms/mainbook-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainbook-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mainbook-ai/well-known/mainbook-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mainbook-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mainbook-ai/hosts/mainbook-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mainbook-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mainbook-ai/vendors/mainbook-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mainbook-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainbook.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://mainbook.ai/support
- group: auth
  title: ''
  type: Security
  url: https://mainbook.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainbook.ai/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://mainbook.ai/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mainbook.ai/api/v1/developer/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.mainbook.ai/api/v1/developer/docs/
- group: auth
  href: https://artifacts.apis.io/mainbook-ai/authentication/mainbook-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mainbook-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mainbook-ai/security/mainbook-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainbook-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainbook.ai/
created: '2026-11-17'
description: MainBook, operated by Human Beyond LLC, offers an AI‑powered bank statement conversion service that transforms PDF statements into Excel, CSV, or JSON files. Users can upload individual PDFs or bulk batches, paying per page with no subscription. The platform emphasizes security with TLS 1.3, AES‑256 encryption, automatic deletion after 24 hours, and GDPR‑compliant data handling. It supports statements from thousands of banks worldwide, providing accurate, reconciled financial data for accountants and bookkeepers.
image: https://mainbook.ai/opengraph-image?5c663311febf9f87
json_schemas:
- name: CreateJobRequest
  property_count: 4
  slug: mainbook-ai-create-job-request
- name: DeveloperBalance
  property_count: 3
  slug: mainbook-ai-developer-balance
- name: DeveloperCreateJobResponse
  property_count: 3
  slug: mainbook-ai-developer-create-job-response
- name: DeveloperJob
  property_count: 11
  slug: mainbook-ai-developer-job
- name: DeveloperJobsPage
  property_count: 3
  slug: mainbook-ai-developer-jobs-page
- name: DeveloperResultTicketResponse
  property_count: 3
  slug: mainbook-ai-developer-result-ticket-response
jsonld:
- class_count: 17
  name: Mainbook Ai Context
  property_count: 37
  slug: mainbook-ai-context
layout: provider
modified: '2026-11-17'
name: MainBook
nav: Providers
network: true
overview: 'MainBook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Developer API and Device Authorization API. Tagged areas include Bank Statement Conversion, PDF to Excel, Data Extraction, and Financial Data Processing.


  The MainBook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MainBook''s developer surface includes support, API reference, authentication, and 22 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: MainBook API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 4
  slug: mainbook-ai-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mainbook-ai/mainbook-ai-2026-12-08T225823.png
security:
- kind: authentication
  name: MainBook Authentication
  slug: mainbook-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MainBook Domain Security
  slug: mainbook-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mainbook-ai-upload-and-retrieve-result
  slug: mainbook-ai-upload-and-retrieve-result
  url: https://artifacts.apis.io/mainbook-ai/skills/mainbook-ai-upload-and-retrieve-result.md
slug: mainbook-ai
tags:
- Bank Statement Conversion
- PDF to Excel
- Data Extraction
- Financial Data Processing
website: https://mainbook.ai/
---
