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
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 11
  name: Xberg Agentic Access
  operation_count: 240
  slug: xberg-io-agentic-access
  summary_line: 240 operations · 112 acting · 11 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Customer-facing audit log endpoints
  name: Xberg Audit API
  slug: xberg-io-audit-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: OIDC/Google human login endpoints
  name: Xberg Auth API
  slug: xberg-io-auth-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Auto-tune job submission, polling, and tuning-profile lifecycle endpoints
  name: Xberg Auto Tune API
  slug: xberg-io-auto-tune-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: The documents API from Xberg, for documents.
  name: Xberg Documents API
  slug: xberg-io-documents-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: 'Asynchronous text enrichment: keywords, entities, labels'
  name: Xberg Enrich API
  slug: xberg-io-enrich-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Document extraction endpoints
  name: Xberg Extract API
  slug: xberg-io-extract-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Structured extraction event endpoints
  name: Xberg Extractions API
  slug: xberg-io-extractions-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Health check endpoints
  name: Xberg Health API
  slug: xberg-io-health-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Project integration endpoints
  name: Xberg Integrations API
  slug: xberg-io-integrations-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Job status endpoints
  name: Xberg Jobs API
  slug: xberg-io-jobs-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: License status and detail endpoints
  name: Xberg License API
  slug: xberg-io-license-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Project teammate enrollment
  name: Xberg Members API
  slug: xberg-io-members-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: The Preset Suggestions API from Xberg, for preset suggestions.
  name: Xberg Preset Suggestions API
  slug: xberg-io-preset-suggestions-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Preset registry endpoints
  name: Xberg Presets API
  slug: xberg-io-presets-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Project extraction settings
  name: Xberg Projects API
  slug: xberg-io-projects-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Anonymous reads of a published data room
  name: Xberg Public Rooms API
  slug: xberg-io-public-rooms-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: RAG ingest, document lifecycle, and collection migration endpoints
  name: Xberg Rag API
  slug: xberg-io-rag-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: 'Data rooms: their items, members, invitations and publication'
  name: Xberg Rooms API
  slug: xberg-io-rooms-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: User-created extraction schema preset CRUD
  name: Xberg Saved Presets API
  slug: xberg-io-saved-presets-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Presigned upload endpoints
  name: Xberg Uploads API
  slug: xberg-io-uploads-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: Usage and billing endpoints
  name: Xberg Usage API
  slug: xberg-io-usage-api
- baseURL: https://api.xberg.io
  baseurl_source: declared
  description: The webhooks API from Xberg, for webhooks.
  name: Xberg Webhooks API
  slug: xberg-io-webhooks-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/xberg-io/vendors/xberg-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xberg-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/xberg-io/agentic-access/xberg-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xberg-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xberg-io/plans/xberg-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xberg-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/rules/xberg-io-rules.yml
  title: ''
  type: Spectral
  url: rules/xberg-io-rules.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/json-ld/xberg-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xberg-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/xberg-io/vocabulary/xberg-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xberg-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xberg-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/data-model/xberg-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xberg-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/conventions/xberg-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xberg-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/conventions/xberg-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xberg-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/errors/xberg-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xberg-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xberg-io/conformance/xberg-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xberg-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xberg-io/llms/xberg-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xberg-io-llms.txt
- group: other
  href: https://artifacts.apis.io/xberg-io/hosts/xberg-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xberg-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xberg.io/terms
- group: auth
  title: ''
  type: Security
  url: https://xberg.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xberg.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://xberg.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xberg-io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xberg.io/getting-started/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.xberg.io/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xberg.io/reference/cli/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xberg.io/
- group: auth
  href: https://artifacts.apis.io/xberg-io/authentication/xberg-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xberg-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xberg-io/security/xberg-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xberg-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xberg.io/
created: '2026-12-24'
description: Xberg provides a self‑hostable document intelligence and Retrieval‑Augmented Generation (RAG) platform. It extracts structured, machine‑readable content from PDFs, images, Office documents and over a hundred file formats, supporting 426 programming languages. The open‑source engine can be run locally or as a managed service, offering OCR, layout detection, table extraction and async webhook delivery for AI pipelines.
image: https://xberg.io/images/xberg-landing-social.png
json_schemas:
- name: CrawlEventV1
  property_count: 0
  slug: xberg-io-crawl-event-v1
- name: CreateCollectionRequest
  property_count: 11
  slug: xberg-io-create-collection-request
- name: CreateSavedPresetRequest
  property_count: 8
  slug: xberg-io-create-saved-preset-request
- name: ExtractionConfig
  property_count: 29
  slug: xberg-io-extraction-config
- name: HealthResponse
  property_count: 7
  slug: xberg-io-health-response
- name: JobResult
  property_count: 8
  slug: xberg-io-job-result
jsonld:
- class_count: 120
  name: Xberg Io Context
  property_count: 309
  slug: xberg-io-context
layout: provider
modified: '2026-12-24'
name: Xberg
nav: Providers
network: true
overview: 'Xberg publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Audit API, Auth API, Auto Tune API, and 19 more. Tagged areas include Document Intelligence, RAG, OCR, Open Source, and AI-Pipelines.


  The Xberg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xberg''s developer surface includes pricing, getting-started guide, changelog, API reference, documentation, authentication, and 20 more developer resources.'
plans:
- name: Xberg Plans Pricing
  plan_count: 4
  slug: xberg-io-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Xberg API Rules
  rule_count: 69
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 17
  slug: xberg-io-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 28.6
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
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Xberg Authentication
  slug: xberg-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xberg Domain Security
  slug: xberg-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: xberg-io-create-and-connect-integration
  slug: xberg-io-create-and-connect-integration
  url: https://artifacts.apis.io/xberg-io/skills/xberg-io-create-and-connect-integration.md
- name: xberg-io-create-and-populate-room
  slug: xberg-io-create-and-populate-room
  url: https://artifacts.apis.io/xberg-io/skills/xberg-io-create-and-populate-room.md
- name: xberg-io-invite-and-manage-members
  slug: xberg-io-invite-and-manage-members
  url: https://artifacts.apis.io/xberg-io/skills/xberg-io-invite-and-manage-members.md
- name: xberg-io-retrieve-job-result
  slug: xberg-io-retrieve-job-result
  url: https://artifacts.apis.io/xberg-io/skills/xberg-io-retrieve-job-result.md
- name: xberg-io-set-project-extraction
  slug: xberg-io-set-project-extraction
  url: https://artifacts.apis.io/xberg-io/skills/xberg-io-set-project-extraction.md
slug: xberg-io
tags:
- Document Intelligence
- RAG
- OCR
- Open Source
- AI-Pipelines
website: https://xberg.io/
---
