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
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: xtra-ocr Agentic Access
  operation_count: 10
  slug: xtraocr-com-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: xtra-ocr provides OCR conversion of PDFs, scans, and photos into structured Markdown.
  name: xtra-ocr API
  slug: xtra-ocr-api
- baseURL: https://xtraocr.com
  baseurl_source: declared
  description: The documents API from xtra-ocr, for documents.
  name: xtra-ocr Documents API
  slug: xtraocr-com-documents-api
- baseURL: https://xtraocr.com
  baseurl_source: declared
  description: The Healthz API from xtra-ocr, for healthz.
  name: xtra-ocr Healthz API
  slug: xtraocr-com-healthz-api
- baseURL: https://xtraocr.com
  baseurl_source: declared
  description: The jobs API from xtra-ocr, for jobs.
  name: xtra-ocr Jobs API
  slug: xtraocr-com-jobs-api
- baseURL: https://xtraocr.com
  baseurl_source: declared
  description: The Pricing API from xtra-ocr, for pricing.
  name: xtra-ocr Pricing API
  slug: xtraocr-com-pricing-api
- baseURL: https://xtraocr.com
  baseurl_source: declared
  description: The usage API from xtra-ocr, for usage.
  name: xtra-ocr Usage API
  slug: xtraocr-com-usage-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/xtraocr-com/agentic-access/xtraocr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xtraocr-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xtraocr-com/plans/xtraocr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xtraocr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xtraocr-com/rules/xtraocr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xtraocr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xtraocr-com/json-ld/xtraocr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xtraocr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xtraocr-com/vocabulary/xtraocr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xtraocr-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xtraocr-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xtraocr-com/data-model/xtraocr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xtraocr-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/xtraocr-com/authentication/xtraocr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xtraocr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xtraocr-com/errors/xtraocr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xtraocr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xtraocr-com/conformance/xtraocr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xtraocr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xtraocr-com/llms/xtraocr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xtraocr-com-llms.txt
- group: other
  href: https://artifacts.apis.io/xtraocr-com/hosts/xtraocr-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xtraocr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xtraocr-com/vendors/xtraocr-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xtraocr-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://xtraocr.com/status
- group: start
  title: ''
  type: Login
  url: https://xtraocr.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://xtraocr.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xtraocr
- group: docs
  href: https://artifacts.apis.io/xtraocr-com/openapi/xtraocr-com-openapi.json
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: openapi/xtraocr-com-openapi.json
- group: auth
  href: https://artifacts.apis.io/xtraocr-com/security/xtraocr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xtraocr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xtraocr.com
- group: docs
  title: ''
  type: Documentation
  url: https://xtraocr.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://xtraocr.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://xtraocr.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xtraocr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xtraocr.com/privacy
created: '2026-12-19'
description: xtra-ocr provides a hosted API that converts PDFs, scans, and photos into structured Markdown, preserving page numbers and line positions. It supports multiple languages and formats, offers a free tier of 200 pages per month and charges $1 per 1,000 pages thereafter. The service runs in France on its own servers, ensuring data privacy without third‑party AI training.
image: https://xtraocr.com/og.jpg
jsonld:
- class_count: 18
  name: Xtraocr Com Context
  property_count: 57
  slug: xtraocr-com-context
layout: provider
modified: '2026-12-19'
name: xtra-ocr
nav: Providers
network: true
overview: 'xtra-ocr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Documents API, Healthz API, Jobs API, and 3 more. Tagged areas include OCR, PDF, Markdown, Artificial Intelligence, and Software-as-a-Service.


  The xtra-ocr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  xtra-ocr''s developer surface includes authentication, changelog, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: xtra-ocr Plans Pricing
  plan_count: 1
  slug: xtraocr-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: xtra-ocr API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 6
  slug: xtraocr-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.01
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: xtra-ocr Authentication
  slug: xtraocr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: xtra-ocr Domain Security
  slug: xtraocr-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: xtraocr-com-create-and-fetch-job
  slug: xtraocr-com-create-and-fetch-job
  url: https://artifacts.apis.io/xtraocr-com/skills/xtraocr-com-create-and-fetch-job.md
slug: xtraocr-com
tags:
- OCR
- PDF
- Markdown
- Artificial Intelligence
- Software-as-a-Service
website: https://xtraocr.com
---
