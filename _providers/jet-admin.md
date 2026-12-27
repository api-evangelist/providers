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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://data.jetadmin.io
  baseurl_source: declared
  description: Jet Admin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Jet Admin API
  slug: jet-admin-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/jet-admin/plans/jet-admin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jet-admin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jet-admin/rules/jet-admin-rules.yml
  title: ''
  type: Spectral
  url: rules/jet-admin-rules.yml
- group: design
  href: https://artifacts.apis.io/jet-admin/json-ld/jet-admin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jet-admin-context.jsonld
- group: design
  href: https://artifacts.apis.io/jet-admin/vocabulary/jet-admin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jet-admin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jet-admin/data-model/jet-admin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jet-admin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jet-admin/changelog/jet-admin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jet-admin-changelog.yml
- group: design
  href: https://artifacts.apis.io/jet-admin/conformance/jet-admin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jet-admin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jet-admin/llms/jet-admin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jet-admin-llms.txt
- group: agent
  href: https://artifacts.apis.io/jet-admin/well-known/jet-admin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jet-admin-well-known.yml
- group: other
  href: https://artifacts.apis.io/jet-admin/hosts/jet-admin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jet-admin-hosts.yml
- group: other
  href: https://artifacts.apis.io/jet-admin/vendors/jet-admin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jet-admin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jetadmin.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.jetadmin.io/blog/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetadmin.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.jetadmin.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jetadmin.io/getting-started/what-can-i-build
- group: auth
  href: https://artifacts.apis.io/jet-admin/security/jet-admin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jet-admin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetadmin.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jetadmin.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jetadmin.io/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jetadmin.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.jetadmin.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.jetadmin.io/contact
coverage:
  checked: '2026-12-17'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://docs.jetadmin.io/user-guide/data-sources/apis/rest-api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Jet Admin provides a low-code/no-code platform that lets businesses build internal tools, admin panels, dashboards, and custom applications directly on their existing data sources. It supports integrations with databases, APIs, and popular SaaS services, offering automation, AI‑assisted app building, role‑based access, and on‑premise deployment options for secure, compliant environments.
json_schemas:
- name: GetIndexMdResponse
  property_count: 3
  slug: jet-admin-get-index-md-response
jsonld:
- class_count: 1
  name: Jet Admin Context
  property_count: 3
  slug: jet-admin-context
layout: provider
modified: '2026-12-17'
name: Jet Admin
nav: Providers
network: true
overview: 'Jet Admin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low-Code, No-Code, Automation, and Artificial Intelligence.


  The Jet Admin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jet Admin''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Jet Admin Plans Pricing
  plan_count: 11
  slug: jet-admin-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Jet Admin API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: jet-admin-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 36.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 37.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jet Admin Domain Security
  slug: jet-admin-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: jet-admin
tags:
- Company
- Low-Code
- No-Code
- Automation
- Artificial Intelligence
- Integration
website: https://jetadmin.io
---
