---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SheetRender API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SheetRender API
  slug: sheetrender-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/sheetrender-com/plans/sheetrender-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sheetrender-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sheetrender-com/rules/sheetrender-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sheetrender-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sheetrender-com/json-ld/sheetrender-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sheetrender-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sheetrender-com/vocabulary/sheetrender-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sheetrender-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sheetrender-com/data-model/sheetrender-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sheetrender-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sheetrender-com/conformance/sheetrender-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sheetrender-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sheetrender-com/llms/sheetrender-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sheetrender-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sheetrender-com/hosts/sheetrender-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sheetrender-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://sheetrender.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sheetrender
- group: auth
  href: https://artifacts.apis.io/sheetrender-com/security/sheetrender-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheetrender-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sheetrender.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sheetrender.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://sheetrender.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://sheetrender.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sheetrender.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sheetrender.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sheetrender.com/terms
created: '2026-11-24'
description: SheetRender provides a PDF mail merge service that turns rows from Excel or Google Sheets into individual PDF documents. Users can upload templates, schedule recurring merges, and have the generated PDFs emailed or saved to Google Drive. The platform offers a free tier, paid plans with custom branding, and a REST API for developers to integrate automated document generation into their workflows.
image: https://sheetrender.com/og/default.png
json_schemas:
- name: GetApiV1DesignsIdResponse
  property_count: 7
  slug: sheetrender-com-get-api-v1-designs-id-response
- name: GetApiV1JobsIdResponse
  property_count: 10
  slug: sheetrender-com-get-api-v1-jobs-id-response
- name: GetApiV1TemplatesIdDatasetsResponse
  property_count: 7
  slug: sheetrender-com-get-api-v1-templates-id-datasets-response
- name: GetDesignsIdResponse
  property_count: 7
  slug: sheetrender-com-get-designs-id-response
- name: PostDesignsRequest
  property_count: 3
  slug: sheetrender-com-post-designs-request
- name: PostJobsRequest
  property_count: 4
  slug: sheetrender-com-post-jobs-request
jsonld:
- class_count: 29
  name: Sheetrender Com Context
  property_count: 30
  slug: sheetrender-com-context
layout: provider
modified: '2026-11-24'
name: SheetRender
nav: Providers
network: true
overview: 'SheetRender is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Mail Merge, Google Sheets, Excel, and Automation.


  The SheetRender catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SheetRender''s developer surface includes documentation, API reference, engineering blog, support, and 14 more developer resources.'
plans:
- name: SheetRender Plans Pricing
  plan_count: 4
  slug: sheetrender-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SheetRender API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: sheetrender-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 31.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SheetRender Domain Security
  slug: sheetrender-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sheetrender-com
tags:
- PDF
- Mail Merge
- Google Sheets
- Excel
- Automation
- Software-as-a-Service
website: https://sheetrender.com/
---
