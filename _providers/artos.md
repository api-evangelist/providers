---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Artos Agentic Access
  operation_count: 26
  slug: artos-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Document Details API from Artos, for document details.
  name: Artos Document Details API
  slug: artos-document-details-api
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Document Sets API from Artos, for document sets.
  name: Artos Document Sets API
  slug: artos-document-sets-api
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Documents API from Artos, for documents.
  name: Artos Documents API
  slug: artos-documents-api
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Files API from Artos, for files.
  name: Artos Files API
  slug: artos-files-api
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Outlines API from Artos, for outlines.
  name: Artos Outlines API
  slug: artos-outlines-api
- baseURL: https://api.artosai.com
  baseurl_source: declared
  description: The Templates API from Artos, for templates.
  name: Artos Templates API
  slug: artos-templates-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/artos/agentic-access/artos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artos-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/artos/rules/artos-rules.yml
  title: ''
  type: Spectral
  url: rules/artos-rules.yml
- group: design
  href: https://artifacts.apis.io/artos/json-ld/artos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artos-context.jsonld
- group: design
  href: https://artifacts.apis.io/artos/vocabulary/artos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/artos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artos/data-model/artos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artos-data-model.yml
- group: design
  href: https://artifacts.apis.io/artos/conventions/artos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artos-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.artosai.com/
- group: auth
  href: https://artifacts.apis.io/artos/security/artos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artos-trust-center.yml
- group: design
  href: https://artifacts.apis.io/artos/lifecycle/artos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artos/errors/artos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artos/conformance/artos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/artos/llms/artos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artos-llms.txt
- group: other
  href: https://artifacts.apis.io/artos/a2a/artos-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/artos-a2a.yml
- group: other
  href: https://artifacts.apis.io/artos/hosts/artos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artos-hosts.yml
- group: build
  href: https://artifacts.apis.io/artos/integrations/artos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/artos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artos/vendors/artos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artos-vendors.yml
- group: build
  href: https://artifacts.apis.io/artos/packages/artos-packages.yml
  title: ''
  type: SDKs
  url: packages/artos-packages.yml
- group: build
  href: https://artifacts.apis.io/artos/packages/artos-packages.yml
  title: ''
  type: Packages
  url: packages/artos-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.artosai.com/sdk-reference/npm-auth-setup
- group: auth
  href: https://artifacts.apis.io/artos/authentication/artos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://artosai.com/
- group: auth
  href: https://artifacts.apis.io/artos/security/artos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artos-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artosai.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.artosai.com/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://artosai.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.artosai.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artosai.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://artosai.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://artosai.com/resources/news
- group: operate
  title: ''
  type: Support
  url: https://support.artosai.com/
- group: operate
  title: ''
  type: Contact
  url: https://artosai.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/artosai
created: '2026-12-09'
description: Artos (Artos, Inc.) is a Y Combinator-backed life sciences AI platform for regulatory and medical writing. It generates regulatory and medical documents from source materials using structured templates with nested sections and content-extraction rules, and exposes a REST API for asynchronous document generation, template and outline management, document sets and authenticated file sessions, with an OnlyOffice editing integration and an npm SDK distributed through GitHub Packages.
image: https://framerusercontent.com/images/ibX5WhejYwd8Jyx7psMqaHdNlM.png
json_schemas:
- name: AddTemplateSectionResponse
  property_count: 6
  slug: artos-add-template-section-response
- name: CreateTemplateRequest
  property_count: 8
  slug: artos-create-template-request
- name: GenerateDocumentRequest
  property_count: 10
  slug: artos-generate-document-request
- name: TaskStatusResponse
  property_count: 4
  slug: artos-task-status-response
- name: UpdateDocumentDetailsRequest
  property_count: 7
  slug: artos-update-document-details-request
- name: UpdateOutlineRequest
  property_count: 5
  slug: artos-update-outline-request
jsonld:
- class_count: 41
  name: Artos Context
  property_count: 97
  slug: artos-context
layout: provider
modified: '2026-12-09'
name: Artos
nav: Providers
network: true
overview: 'Artos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Document Details API, Document Sets API, Documents API, and 3 more. Tagged areas include Company, Life Sciences, Regulatory Writing, Medical Writing, and Document Generation.


  The Artos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Artos'' developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, support, and 27 more developer resources.'
plans:
- name: Artos Plans Pricing
  plan_count: 0
  slug: artos-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Artos Rate Limits
  slug: artos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Artos API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: artos-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 12.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 46.9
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Artos Authentication
  slug: artos-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Artos Domain Security
  slug: artos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Artos Trust Center
  slug: artos-trust-center
  summary_line: SOC 2 Type 2
skill_count: 2
skills:
- name: artos-generate-document
  slug: artos-generate-document
  url: https://artifacts.apis.io/artos/skills/artos-generate-document.md
- name: artos-manage-templates
  slug: artos-manage-templates
  url: https://artifacts.apis.io/artos/skills/artos-manage-templates.md
slug: artos
tags:
- Company
- Life Sciences
- Regulatory Writing
- Medical Writing
- Document Generation
- Artificial Intelligence
- Templates
website: https://artosai.com/
---
