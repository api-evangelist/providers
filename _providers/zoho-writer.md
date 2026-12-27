---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Zoho Writer Agentic Access
  operation_count: 51
  slug: zoho-writer-agentic-access
  summary_line: 51 operations · 38 acting
api_count: 8
apis:
- description: REST API for programmatic document creation, editing, mail merge, electronic signing, webhook automation, and multi-format document export. Supports Document, Meta, Combine, Merge, and Sign API catego
  name: Zoho Writer API
  slug: zoho-writer-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Combine multiple PDF documents into one
  name: Zoho Writer Combine API
  slug: zoho-writer-combine-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Create, upload, list, download, and inspect documents
  name: Zoho Writer Documents API
  slug: zoho-writer-documents-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: 'Mail-merge operations: merge to bytes, link, store, invoke, or sign'
  name: Zoho Writer Merge API
  slug: zoho-writer-merge-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Electronic signature workflows via Zoho Sign
  name: Zoho Writer Signatures API
  slug: zoho-writer-signatures-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: List, create, copy, inspect and delete merge templates
  name: Zoho Writer Templates API
  slug: zoho-writer-templates-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Translate a document, returning it directly or delivering it via webhook
  name: Zoho Writer Translation API
  slug: zoho-writer-translation-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Publish a document online and unpublish it
  name: Zoho Writer Publish API
  slug: zoho-writer-publish-api
- baseURL: https://www.zohoapis.com/writer/api/v1
  baseurl_source: declared
  description: Integrates Zoho Writer documents, plain or merged from a template individually or in bulk, with e-signature services, routing them to one or more recipients for signing, approval, or viewing, with con
  name: Zoho Writer Sign API
  slug: zoho-writer-sign-api
artifact_total: 34
collections:
- collection_type: open
  name: Zoho Writer Combine API
  slug: open-zoho-writer-combine-api
- collection_type: open
  name: Zoho Writer Combine Documents API
  slug: open-zoho-writer-documents-api
- collection_type: open
  name: Zoho Writer Combine Merge API
  slug: open-zoho-writer-merge-api
- collection_type: open
  name: Zoho Writer Combine Signatures API
  slug: open-zoho-writer-signatures-api
common:
- group: agent
  href: https://artifacts.apis.io/zoho-writer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/conventions/zoho-writer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-writer-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/lifecycle/zoho-writer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-writer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/rules/zoho-writer-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-writer-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/rules/zoho-writer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-writer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/json-ld/zoho-writer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-writer-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-writer/vocabulary/zoho-writer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-writer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-writer/data-model/zoho-writer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-writer-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-writer/conformance/zoho-writer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-writer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-writer/llms/zoho-writer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-writer-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-writer/well-known/zoho-writer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-writer-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-writer/well-known/zoho-writer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-writer-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-writer/hosts/zoho-writer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-writer-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-writer/integrations/zoho-writer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-writer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-writer/vendors/zoho-writer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-writer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zoho.com/writer/help/api/v1/getting-started.html?src=pd-menu
- group: agent
  href: https://artifacts.apis.io/zoho-writer/agentic-access/zoho-writer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-writer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-writer/security/zoho-writer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-writer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-writer/security/zoho-writer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-writer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-writer/authentication/zoho-writer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-writer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-writer/scopes/zoho-writer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-writer-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/writer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/writer/help/api/v1/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoho
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/writer/
- group: commercial
  title: ''
  type: Pricing
  url: https://help.zoho.com/portal/en/kb/writer/writer-add-ons/pricing-faq/articles/how-can-i-purchase-the-writer-add-on
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com
- group: other
  title: ''
  type: X
  url: https://x.com/ZohoWriter
- group: commercial
  href: https://artifacts.apis.io/zoho-writer/plans/zoho-writer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-writer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-writer/rate-limits/zoho-writer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-writer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-writer/finops/zoho-writer-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-writer-finops.yml
created: '2026-06-13'
description: Zoho Writer is an online word processor with a REST API for creating, editing, merging, converting, and signing documents, and automating document workflows within the Zoho ecosystem. The API supports document CRUD operations, mail merge with templates, fillable forms, electronic signatures via Zoho Sign integration, webhook-triggered automation, and multi-format document export (PDF, DOCX, HTML). OAuth 2.0 authentication is used with domain-specific base URLs across global data centers.
finops:
- has_sources: false
  method: generated
  name: Zoho Writer Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-writer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-writer.png
json_schemas:
- name: ZohoWriterDocument
  property_count: 30
  slug: document
- name: CombineJobStatusResponse
  property_count: 0
  slug: zoho-writer-combine-job-status-response
- name: DocumentListResponse
  property_count: 0
  slug: zoho-writer-document-list-response
- name: DocumentObject
  property_count: 0
  slug: zoho-writer-document-object
- name: MergeEmailDispatchResponse
  property_count: 0
  slug: zoho-writer-merge-email-dispatch-response
- name: TemplateObject
  property_count: 0
  slug: zoho-writer-template-object
- name: TranslateJobStatusResponse
  property_count: 0
  slug: zoho-writer-translate-job-status-response
jsonld:
- class_count: 37
  name: Zoho Writer Context
  property_count: 0
  slug: zoho-writer-context
layout: provider
modified: '2026-11-25'
name: Zoho Writer
nav: Providers
network: true
overview: 'Zoho Writer publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Combine API, Documents API, Merge API, and 6 more. Tagged areas include Documents, Word Processor, Mail Merge, Document Generation, and E-Signature.


  The Zoho Writer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zoho Writer''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Zoho Writer Plans Pricing
  plan_count: 3
  slug: zoho-writer-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 68
  name: Zoho Writer Rate Limits
  slug: zoho-writer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zoho Writer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zoho-writer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Zoho Writer API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: zoho-writer-rules
scopes:
- name: Zoho Writer Scopes
  scope_count: 6
  slug: zoho-writer-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 50.6
    discoverability: 89.3
    operational_transparency: 61.9
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-writer/zoho-writer-2026-06-20T201950.png
security:
- kind: authentication
  name: Zoho Writer Authentication
  slug: zoho-writer-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Writer Domain Security
  slug: zoho-writer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Writer Vulnerability Disclosure
  slug: zoho-writer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: manage-document-lifecycle
  slug: zoho-writer-manage-document-lifecycle
  url: https://artifacts.apis.io/zoho-writer/skills/zoho-writer-manage-document-lifecycle.md
- name: merge-and-sign
  slug: zoho-writer-merge-and-sign
  url: https://artifacts.apis.io/zoho-writer/skills/zoho-writer-merge-and-sign.md
- name: merge-template-to-pdf
  slug: zoho-writer-merge-template-to-pdf
  url: https://artifacts.apis.io/zoho-writer/skills/zoho-writer-merge-template-to-pdf.md
slug: zoho-writer
tags:
- Documents
- Word Processor
- Mail Merge
- Document Generation
- E-Signature
- Zoho
- Office Suite
- Automation
website: https://www.zoho.com/writer/
---
