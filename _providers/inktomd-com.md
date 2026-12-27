---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: File‑to‑Markdown conversion API offering endpoints for converting PDFs, Word, Excel, and many other formats to Markdown.
  name: InkTomd API
  slug: inktomd-api
- description: 'inktomd API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: inktomd API
  slug: inktomd-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/inktomd-com/rules/inktomd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inktomd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inktomd-com/json-ld/inktomd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inktomd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/inktomd-com/vocabulary/inktomd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inktomd-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inktomd-com/data-model/inktomd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inktomd-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/inktomd-com/changelog/inktomd-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inktomd-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/inktomd-com/conformance/inktomd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inktomd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inktomd-com/llms/inktomd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inktomd-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/inktomd-com/well-known/inktomd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inktomd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/inktomd-com/hosts/inktomd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inktomd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inktomd-com/vendors/inktomd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inktomd-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inktomd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inktomd.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.inktomd.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.inktomd.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.inktomd.com/blog
- group: auth
  href: https://artifacts.apis.io/inktomd-com/security/inktomd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inktomd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inktomd.com/
coverage:
  checked: '2026-11-12'
  detail: API documentation is HTML without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.inktomd.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InkTomd provides free, token-efficient file‑to‑Markdown conversion tools designed for AI workflows. Users can drop PDFs, Word docs, spreadsheets, code, and many other formats to obtain clean Markdown without storing files, reducing token waste and improving LLM output quality. The service runs in‑memory, deletes files immediately, and requires no account.
image: https://www.inktomd.com/opengraph-image
json_schemas:
- name: GetHealthResponse
  property_count: 1
  slug: inktomd-com-get-health-response
- name: PostApiConvertRequest
  property_count: 1
  slug: inktomd-com-post-api-convert-request
- name: PostConvertRequest
  property_count: 1
  slug: inktomd-com-post-convert-request
- name: PostConvertResponse
  property_count: 1
  slug: inktomd-com-post-convert-response
- name: PostConvertUrlRequest
  property_count: 1
  slug: inktomd-com-post-convert-url-request
- name: PostConvertUrlResponse
  property_count: 1
  slug: inktomd-com-post-convert-url-response
jsonld:
- class_count: 7
  name: Inktomd Com Context
  property_count: 4
  slug: inktomd-com-context
layout: provider
modified: '2026-11-12'
name: inktomd
nav: Providers
network: true
overview: 'inktomd is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Markdown, File Conversion, and Open Source.


  The inktomd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  inktomd''s developer surface includes changelog, engineering blog, and 15 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: inktomd API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: inktomd-com-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inktomd-com/inktomd-com-2026-12-08T220604.png
security:
- kind: domain-security
  name: inktomd Domain Security
  slug: inktomd-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: inktomd-com
tags:
- Company
- Artificial Intelligence
- Markdown
- File Conversion
- Open Source
website: https://inktomd.com/
---
