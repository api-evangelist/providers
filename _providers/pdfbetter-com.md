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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: PDFBetter Agentic Access
  operation_count: 31
  slug: pdfbetter-com-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Fill one document per spreadsheet row.
  name: PDFBetter Bulk fill API
  slug: pdfbetter-com-bulk-fill-api
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Create documents from a file, a URL or a template; fill fields; export PDFs.
  name: PDFBetter Documents API
  slug: pdfbetter-com-documents-api
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Read published forms and their responses.
  name: PDFBetter Forms API
  slug: pdfbetter-com-forms-api
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Send documents for e-signature and track every step.
  name: PDFBetter Signature requests API
  slug: pdfbetter-com-signature-requests-api
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Your reusable templates and the PDFBetter template library.
  name: PDFBetter Templates API
  slug: pdfbetter-com-templates-api
- baseURL: https://api.pdfbetter.com
  baseurl_source: declared
  description: Receive signed event notifications.
  name: PDFBetter Webhook endpoints API
  slug: pdfbetter-com-webhook-endpoints-api
artifact_total: 22
asyncapis:
- description: ''
  name: Pdfbetter Com Webhooks
  slug: pdfbetter-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pdfbetter-com/agentic-access/pdfbetter-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfbetter-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pdfbetter-com/plans/pdfbetter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfbetter-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/rules/pdfbetter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfbetter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/json-ld/pdfbetter-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfbetter-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/vocabulary/pdfbetter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfbetter-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pdfbetter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/asyncapi/pdfbetter-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pdfbetter-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/data-model/pdfbetter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfbetter-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/conventions/pdfbetter-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pdfbetter-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/conventions/pdfbetter-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pdfbetter-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pdfbetter-com/authentication/pdfbetter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfbetter-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/errors/pdfbetter-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfbetter-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdfbetter-com/conformance/pdfbetter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfbetter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfbetter-com/llms/pdfbetter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfbetter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdfbetter-com/well-known/pdfbetter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfbetter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfbetter-com/hosts/pdfbetter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfbetter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfbetter-com/vendors/pdfbetter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfbetter-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfbetter.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.pdfbetter.com/
- group: auth
  title: ''
  type: Security
  url: https://pdfbetter.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfbetter.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://pdfbetter.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pdfbetter.com/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://pdfbetter.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://pdfbetter.com/changelog/
- group: auth
  href: https://artifacts.apis.io/pdfbetter-com/security/pdfbetter-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfbetter-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfbetter-com/security/pdfbetter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfbetter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfbetter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfbetter.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfbetter.com/pricing/
created: '2026-11-20'
description: PDFBetter provides an AI‑native PDF editor that enables users to edit, fill, sign, redact, translate, and convert PDF documents via natural‑language commands. The service integrates with Google Drive, Dropbox, Zapier and other apps, offering automation and workflow capabilities while allowing users to approve each AI‑suggested change. This platform targets individuals and teams needing fast, intelligent PDF manipulation.
image: https://pdfbetter.com/opengraph-image/
json_schemas:
- name: FieldList
  property_count: 5
  slug: pdfbetter-com-field-list
- name: Job
  property_count: 14
  slug: pdfbetter-com-job
- name: Reminder
  property_count: 2
  slug: pdfbetter-com-reminder
- name: SignatureRequestDetail
  property_count: 17
  slug: pdfbetter-com-signature-request-detail
- name: SignatureRequestList
  property_count: 4
  slug: pdfbetter-com-signature-request-list
- name: SignatureRequest
  property_count: 16
  slug: pdfbetter-com-signature-request
jsonld:
- class_count: 21
  name: Pdfbetter Com Context
  property_count: 60
  slug: pdfbetter-com-context
layout: provider
modified: '2026-11-20'
name: PDFBetter
nav: Providers
network: true
overview: 'PDFBetter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk fill API, Documents API, Forms API, and 3 more. Tagged areas include Company, Artificial Intelligence, PDF, Editor, and Automation.


  The PDFBetter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PDFBetter''s developer surface includes authentication, support, getting-started guide, engineering blog, API reference, documentation, pricing, and 23 more developer resources.'
plans:
- name: PDFBetter Plans Pricing
  plan_count: 5
  slug: pdfbetter-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: PDFBetter API Rules
  rule_count: 71
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 2
  slug: pdfbetter-com-rules
score:
  band: strong
  composite: 57.0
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
    base: 55.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
  name: PDFBetter Authentication
  slug: pdfbetter-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PDFBetter Domain Security
  slug: pdfbetter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PDFBetter Vulnerability Disclosure
  slug: pdfbetter-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: pdfbetter-com-create-and-retrieve-signature-request
  slug: pdfbetter-com-create-and-retrieve-signature-request
  url: https://artifacts.apis.io/pdfbetter-com/skills/pdfbetter-com-create-and-retrieve-signature-request.md
- name: pdfbetter-com-create-fill-export-document
  slug: pdfbetter-com-create-fill-export-document
  url: https://artifacts.apis.io/pdfbetter-com/skills/pdfbetter-com-create-fill-export-document.md
slug: pdfbetter-com
tags:
- Company
- Artificial Intelligence
- PDF
- Editor
- Automation
website: https://pdfbetter.com/
---
