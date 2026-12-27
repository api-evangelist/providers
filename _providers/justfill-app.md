---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JustFill PDF Automation API (MCP) for programmatic PDF form filling.
  name: JustFill API
  slug: justfill-api
- description: 'justfill-app API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: justfill-app API
  slug: justfill-app-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/justfill-app/mcp/justfill-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/justfill-app-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/justfill-app/plans/justfill-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justfill-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justfill-app/rules/justfill-app-rules.yml
  title: ''
  type: Spectral
  url: rules/justfill-app-rules.yml
- group: design
  href: https://artifacts.apis.io/justfill-app/json-ld/justfill-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justfill-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/justfill-app/vocabulary/justfill-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justfill-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/justfill-app/data-model/justfill-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justfill-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://justfill.app/terms
- group: design
  href: https://artifacts.apis.io/justfill-app/conformance/justfill-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justfill-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justfill-app/llms/justfill-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justfill-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/justfill-app/well-known/justfill-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/justfill-app-security.txt
- group: agent
  href: https://artifacts.apis.io/justfill-app/well-known/justfill-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justfill-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/justfill-app/hosts/justfill-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justfill-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justfill.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justfill.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://justfill.app/guides/canva-fillable-pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://justfill.app/solutions/i-9-bulk-onboarding
- group: auth
  href: https://artifacts.apis.io/justfill-app/security/justfill-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/justfill-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justfill-app/security/justfill-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justfill-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justfill.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://justfill.app/pricing
- group: commercial
  href: https://artifacts.apis.io/justfill-app/terms/justfill-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/justfill-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/justfill-app/privacy/justfill-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/justfill-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/justfill-app/eligibility/justfill-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/justfill-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/justfill-app/ai-preferences/justfill-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/justfill-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/justfill-app/data-license/justfill-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/justfill-app-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://justfill.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: JustFill is an AI‑powered web application that fills out PDF forms, including scanned and non‑fillable documents. By detecting form fields visually, it lets users type data, upload CSV/Excel rows, and generate filled PDFs automatically. The service offers free and paid plans, supports voice dictation, batch processing, and ensures data security with encryption and limited retention. It operates entirely in the browser without requiring Adobe.
image: https://justfill.app/favicon.svg
json_schemas:
- name: GetApiAuthDataExportArchiveResponse
  property_count: 1
  slug: justfill-app-get-api-auth-data-export-archive-response
- name: GetApiAuthDataExportResponse
  property_count: 3
  slug: justfill-app-get-api-auth-data-export-response
jsonld:
- class_count: 2
  name: Justfill App Context
  property_count: 1
  slug: justfill-app-context
layout: provider
modified: '2026-10-30'
name: justfill-app
nav: Providers
network: true
overview: 'justfill-app is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, PDF, Form Filling, and Software-as-a-Service.


  The justfill-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  justfill-app''s developer surface includes documentation, getting-started guide, pricing, and 22 more developer resources.'
plans:
- name: justfill-app Plans Pricing
  plan_count: 5
  slug: justfill-app-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: justfill-app Rate Limits
  slug: justfill-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: justfill-app API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: justfill-app-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 34.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 33
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justfill-app/justfill-app-2026-11-03T134256.png
security:
- kind: authentication
  name: justfill-app Authentication
  slug: justfill-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: justfill-app Domain Security
  slug: justfill-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: justfill-app Vulnerability Disclosure
  slug: justfill-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: justfill-app
tags:
- Company
- Artificial Intelligence
- PDF
- Form Filling
- Software-as-a-Service
website: https://justfill.app/
---
