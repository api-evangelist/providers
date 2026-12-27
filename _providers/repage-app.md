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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Repage REST API provides programmatic access to publish and manage HTML documents. All endpoints accept and return JSON. Authentication via API key or session cookie. Base URL https://www.repage.app.
  name: Repage API
  slug: repage-api
- description: 'Repage API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Repage API
  slug: repage-app-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/repage-app/rules/repage-app-rules.yml
  title: ''
  type: Spectral
  url: rules/repage-app-rules.yml
- group: design
  href: https://artifacts.apis.io/repage-app/json-ld/repage-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repage-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/repage-app/vocabulary/repage-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repage-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/repage-app/data-model/repage-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repage-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/repage-app/authentication/repage-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/repage-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/repage-app/conformance/repage-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repage-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repage-app/llms/repage-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repage-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/repage-app/well-known/repage-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repage-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/repage-app/hosts/repage-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repage-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/repage-app/vendors/repage-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repage-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.repage.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.repage.app/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.repage.app/docs/mcp
- group: auth
  href: https://artifacts.apis.io/repage-app/security/repage-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repage-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.repage.app/
coverage:
  checked: '2026-11-23'
  detail: API documentation is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.repage.app/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Repage provides a free, beautifully organized space for your documents, plans, and notes. It enables publishing Markdown or HTML to clean shareable links, organizing everything into projects, and taking your files anywhere – download them, self‑host them, or open them in Obsidian. The platform supports integrations with AI tools like Claude and ChatGPT, offering features for project docs, training programs, and collaborative planning.
image: https://www.repage.app/opengraph-image?fae64d53d9218a46
json_schemas:
- name: GetApiDocumentsIdResponse
  property_count: 3
  slug: repage-app-get-api-documents-id-response
- name: GetApiDocumentsIdVersionsResponse
  property_count: 2
  slug: repage-app-get-api-documents-id-versions-response
- name: PostApiDocumentsIdRevertRequest
  property_count: 1
  slug: repage-app-post-api-documents-id-revert-request
- name: PostApiDocumentsIdRevertResponse
  property_count: 2
  slug: repage-app-post-api-documents-id-revert-response
- name: PostApiDocumentsResponse
  property_count: 4
  slug: repage-app-post-api-documents-response
- name: PutApiDocumentsIdResponse
  property_count: 2
  slug: repage-app-put-api-documents-id-response
jsonld:
- class_count: 8
  name: Repage App Context
  property_count: 10
  slug: repage-app-context
layout: provider
modified: '2026-11-23'
name: Repage
nav: Providers
network: true
overview: 'Repage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documents, Collaboration, AI Integration, and Productivity.


  The Repage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Repage''s developer surface includes authentication, getting-started guide, and 13 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Repage API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: repage-app-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Repage Authentication
  slug: repage-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Repage Domain Security
  slug: repage-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: repage-app
tags:
- Company
- Documents
- Collaboration
- AI Integration
- Productivity
website: https://www.repage.app/
---
