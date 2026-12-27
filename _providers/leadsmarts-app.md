---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LeadSmarts provides an MCP server for AI‑powered lead qualification. Documentation is at https://leadsmarts.app/developers. No machine‑readable contract was found.
  name: LeadSmarts API
  slug: leadsmarts-api
- baseURL: https://mcp.leadsmarts.app
  baseurl_source: declared
  description: 'LeadSmarts API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LeadSmarts API
  slug: leadsmarts-app-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/leadsmarts-app/rules/leadsmarts-app-rules.yml
  title: ''
  type: Spectral
  url: rules/leadsmarts-app-rules.yml
- group: design
  href: https://artifacts.apis.io/leadsmarts-app/json-ld/leadsmarts-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadsmarts-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadsmarts-app/vocabulary/leadsmarts-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadsmarts-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadsmarts-app/data-model/leadsmarts-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadsmarts-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadsmarts-app/conformance/leadsmarts-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadsmarts-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/leadsmarts-app/hosts/leadsmarts-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadsmarts-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadsmarts-app/vendors/leadsmarts-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadsmarts-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leadsmarts-app/security/leadsmarts-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadsmarts-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadsmarts.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://leadsmarts.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://leadsmarts.app/qualify/
- group: start
  title: ''
  type: Login
  url: https://app.leadsmarts.app
- group: start
  title: ''
  type: SignUp
  url: https://app.leadsmarts.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadsmarts.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadsmarts.app/terms
coverage:
  checked: '2026-11-15'
  detail: The provider's API host app.leadsmarts.app returns HTML for /openapi.json instead of a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://app.leadsmarts.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadSmarts provides AI‑powered lead qualification with receipts, researching leads on the live web, scoring them, and supplying evidence for sales teams. The platform integrates with CRMs, offers free qualification of the first five leads, and emphasizes privacy and data security, as detailed in its privacy policy and terms of service.
image: https://leadsmarts.app/og-image.png
json_schemas:
- name: PostRequest
  property_count: 3
  slug: leadsmarts-app-post-request
jsonld:
- class_count: 1
  name: Leadsmarts App Context
  property_count: 3
  slug: leadsmarts-app-context
layout: provider
modified: '2026-11-15'
name: LeadSmarts
nav: Providers
network: true
overview: 'LeadSmarts is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Qualification, Artificial Intelligence, Sales Enablement, B2B SaaS, and Privacy.


  The LeadSmarts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeadSmarts'' developer surface includes documentation, signup flow, and 13 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: LeadSmarts API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: leadsmarts-app-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadsmarts-app/leadsmarts-app-2026-12-08T224139.png
security:
- kind: domain-security
  name: LeadSmarts Domain Security
  slug: leadsmarts-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leadsmarts-app
tags:
- Lead Qualification
- Artificial Intelligence
- Sales Enablement
- B2B SaaS
- Privacy
website: https://leadsmarts.app/
---
