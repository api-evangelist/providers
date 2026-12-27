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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Invoice Data Extraction Agentic Access
  operation_count: 14
  slug: invoicedataextraction-com-agentic-access
  summary_line: 14 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.invoicedataextraction.com/v1
  baseurl_source: declared
  description: The account's credit balance.
  name: Invoice Data Extraction Credits API
  slug: invoicedataextraction-com-credits-api
- baseURL: https://api.invoicedataextraction.com/v1
  baseurl_source: declared
  description: Submit, wait for, read, list, answer, cancel and delete extractions.
  name: Invoice Data Extraction Extractions API
  slug: invoicedataextraction-com-extractions-api
- baseURL: https://api.invoicedataextraction.com/v1
  baseurl_source: declared
  description: Register the files of one upload session, upload each file in parts to signed URLs, and complete each file. Every upload endpoint shares one rate limit of 600 requests per minute per API key.
  name: Invoice Data Extraction Uploads API
  slug: invoicedataextraction-com-uploads-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/invoicedataextraction-com/capabilities/invoicedataextraction-com-capability-edges.yml
  title: Invoice Data Extraction Business Capability Map
  type: CapabilityMap
  url: capabilities/invoicedataextraction-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invoicedataextraction-com/agentic-access/invoicedataextraction-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoicedataextraction-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invoicedataextraction-com/plans/invoicedataextraction-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicedataextraction-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/rules/invoicedataextraction-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicedataextraction-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/json-ld/invoicedataextraction-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invoicedataextraction-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/vocabulary/invoicedataextraction-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicedataextraction-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invoicedataextraction-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/data-model/invoicedataextraction-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoicedataextraction-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/invoicedataextraction-com/changelog/invoicedataextraction-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/invoicedataextraction-com-changelog.yml
- group: operate
  href: https://artifacts.apis.io/invoicedataextraction-com/lifecycle/invoicedataextraction-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/invoicedataextraction-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/lifecycle/invoicedataextraction-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invoicedataextraction-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/errors/invoicedataextraction-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoicedataextraction-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invoicedataextraction-com/conformance/invoicedataextraction-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicedataextraction-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicedataextraction-com/llms/invoicedataextraction-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicedataextraction-com-llms.txt
- group: other
  href: https://artifacts.apis.io/invoicedataextraction-com/hosts/invoicedataextraction-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicedataextraction-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicedataextraction-com/vendors/invoicedataextraction-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicedataextraction-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/invoicedataextraction-com/packages/invoicedataextraction-com-packages.yml
  title: ''
  type: Packages
  url: packages/invoicedataextraction-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicedataextraction.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://invoicedataextraction.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@invoicedataextraction/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicedataextraction.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicedataextraction.com/pricing
- group: start
  title: ''
  type: Login
  url: https://invoicedataextraction.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invoicedataextraction
- group: operate
  title: ''
  type: ChangeLog
  url: https://invoicedataextraction.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://invoicedataextraction.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://invoicedataextraction.com/docs/api
- group: auth
  href: https://artifacts.apis.io/invoicedataextraction-com/authentication/invoicedataextraction-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoicedataextraction-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/invoicedataextraction-com/security/invoicedataextraction-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invoicedataextraction-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invoicedataextraction-com/security/invoicedataextraction-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicedataextraction-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicedataextraction.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/invoicedataextraction/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://invoicedataextraction.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://invoicedataextraction.com/.well-known/skills/index.json
created: '2026-11-12'
description: Invoice Data Extraction, powered by DEH Technologies LLC, offers AI-driven extraction of invoices, receipts, bank statements, payroll data, and other financial documents. Users can upload PDFs or images and receive structured data in Excel, CSV, or JSON formats. The service provides a pay‑per‑use model with 50 free pages per month, no subscription, and credits that last 18 months. It targets accountants, bookkeepers, AP teams, and business owners seeking automated data entry.
image: https://invoicedataextraction.com/og-image.png
json_schemas:
- name: CreateUploadSessionResponse
  property_count: 3
  slug: invoicedataextraction-com-create-upload-session-response
- name: ExtractionCancelled
  property_count: 7
  slug: invoicedataextraction-com-extraction-cancelled
- name: ExtractionResultsResponse
  property_count: 16
  slug: invoicedataextraction-com-extraction-results-response
- name: ExtractionStatusResponse
  property_count: 0
  slug: invoicedataextraction-com-extraction-status-response
- name: GetUploadPartUrlsResponse
  property_count: 6
  slug: invoicedataextraction-com-get-upload-part-urls-response
- name: SubmitExtractionRequest
  property_count: 7
  slug: invoicedataextraction-com-submit-extraction-request
jsonld:
- class_count: 47
  name: Invoicedataextraction Com Context
  property_count: 104
  slug: invoicedataextraction-com-context
layout: provider
modified: '2026-11-12'
name: Invoice Data Extraction
nav: Providers
network: true
overview: 'Invoice Data Extraction publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credits API, Extractions API, and Uploads API. Tagged areas include Finance, Artificial Intelligence, Data Extraction, Invoicing, and Automation.


  The Invoice Data Extraction catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invoice Data Extraction''s developer surface includes changelog, pricing, engineering blog, API reference, authentication, and 29 more developer resources.'
plans:
- name: Invoice Data Extraction Plans Pricing
  plan_count: 9
  slug: invoicedataextraction-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Invoice Data Extraction API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: invoicedataextraction-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoicedataextraction-com/invoicedataextraction-com-2026-12-08T221121.png
security:
- kind: authentication
  name: Invoice Data Extraction Authentication
  slug: invoicedataextraction-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Invoice Data Extraction Domain Security
  slug: invoicedataextraction-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Invoice Data Extraction Vulnerability Disclosure
  slug: invoicedataextraction-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: invoicedataextraction-com-extract-invoice
  slug: invoicedataextraction-com-extract-invoice
  url: https://artifacts.apis.io/invoicedataextraction-com/skills/invoicedataextraction-com-extract-invoice.md
- name: invoicedataextraction-com-upload-file
  slug: invoicedataextraction-com-upload-file
  url: https://artifacts.apis.io/invoicedataextraction-com/skills/invoicedataextraction-com-upload-file.md
slug: invoicedataextraction-com
tags:
- Finance
- Artificial Intelligence
- Data Extraction
- Invoicing
- Automation
website: https://invoicedataextraction.com/
---
