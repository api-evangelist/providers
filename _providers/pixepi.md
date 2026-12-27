---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: External developer API for Pixepi tools providing PDF, image and text processing.
  name: Pixepi API
  slug: pixepi-api
- baseURL: https://api.pixepi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Apps API from Pixepi — 11 operation(s) for apps.
  name: Pixepi Apps API
  slug: pixepi-apps-api
- baseURL: https://api.pixepi.com
  baseurl_source: declared
  description: The Jobs API from Pixepi — 2 operation(s) for jobs.
  name: Pixepi Jobs API
  slug: pixepi-jobs-api
- baseURL: https://api.pixepi.com
  baseurl_source: declared
  description: The Usage API from Pixepi — 1 operation(s) for usage.
  name: Pixepi Usage API
  slug: pixepi-usage-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/pixepi/rules/pixepi-rules.yml
  title: ''
  type: Spectral
  url: rules/pixepi-rules.yml
- group: design
  href: https://artifacts.apis.io/pixepi/json-ld/pixepi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixepi-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixepi/vocabulary/pixepi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixepi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixepi/conformance/pixepi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixepi-conformance.yml
- group: design
  href: https://artifacts.apis.io/pixepi/data-model/pixepi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixepi-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixepi/errors/pixepi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixepi-problem-types.yml
- group: other
  href: https://artifacts.apis.io/pixepi/hosts/pixepi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixepi-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixepi/vendors/pixepi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixepi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixepi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixepi.com/privacy
- group: start
  title: ''
  type: Login
  url: https://pixepi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://pixepi.com/developers
- group: auth
  href: https://artifacts.apis.io/pixepi/security/pixepi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixepi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixepi.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.pixepi.com/api/v1
- group: commercial
  href: https://artifacts.apis.io/pixepi/terms/pixepi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixepi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pixepi/privacy/pixepi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pixepi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pixepi/eligibility/pixepi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pixepi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pixepi/ai-preferences/pixepi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pixepi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pixepi/data-license/pixepi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pixepi-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://pixepi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Pixepi provides practical online tools for PDFs, images, text and more, allowing users to process files via HTTP APIs without installing software or signing up. The platform offers a range of utilities such as PDF conversion, image manipulation, and OCR, accessible through a bearer‑key secured REST API. It targets developers needing quick, free‑tier access to common document processing tasks.
image: https://pixepi.com/og-image.png?app=core
json_schemas:
- name: Job
  property_count: 5
  slug: pixepi-job
jsonld:
- class_count: 2
  name: Pixepi Context
  property_count: 9
  slug: pixepi-context
layout: provider
modified: '2026-10-15'
name: Pixepi
nav: Providers
network: true
overview: 'Pixepi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Apps API, Jobs API, Usage API, and 1 more. Tagged areas include Company, Tools, PDF, and Image.


  The Pixepi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixepi''s developer surface includes API reference, documentation, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Pixepi API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: pixepi-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixepi/pixepi-2026-11-03T141247.png
security:
- kind: domain-security
  name: Pixepi Domain Security
  slug: pixepi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pixepi
tags:
- Company
- Tools
- PDF
- Image
website: https://pixepi.com
---
