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
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing Medicaid eligibility criteria and related resources.
  name: Eldercare Resource Planning API
  slug: eldercare-resource-planning-api
- description: 'Eldercare Resource Planning API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Eldercare Resource Planning API
  slug: eldercareresourceplanning-org-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/eldercareresourceplanning-org/rules/eldercareresourceplanning-org-rules.yml
  title: ''
  type: Spectral
  url: rules/eldercareresourceplanning-org-rules.yml
- group: design
  href: https://artifacts.apis.io/eldercareresourceplanning-org/json-ld/eldercareresourceplanning-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eldercareresourceplanning-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/eldercareresourceplanning-org/vocabulary/eldercareresourceplanning-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eldercareresourceplanning-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eldercareresourceplanning-org/data-model/eldercareresourceplanning-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eldercareresourceplanning-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/eldercareresourceplanning-org/conformance/eldercareresourceplanning-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eldercareresourceplanning-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eldercareresourceplanning-org/llms/eldercareresourceplanning-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eldercareresourceplanning-org-llms.txt
- group: other
  href: https://artifacts.apis.io/eldercareresourceplanning-org/hosts/eldercareresourceplanning-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eldercareresourceplanning-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/eldercareresourceplanning-org/vendors/eldercareresourceplanning-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eldercareresourceplanning-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eldercareresourceplanning.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eldercareresourceplanning.org/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.eldercareresourceplanning.org/about/team/
- group: docs
  title: ''
  type: Documentation
  url: https://api.eldercareresourceplanning.org/docs/
- group: auth
  href: https://artifacts.apis.io/eldercareresourceplanning-org/security/eldercareresourceplanning-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eldercareresourceplanning-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eldercareresourceplanning.org/
coverage:
  checked: '2026-11-06'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://api.eldercareresourceplanning.org/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Eldercare Resource Planning (ECR Planning) is a national Medicaid planning organization that helps families qualify for long‑term care benefits. The site explains the complexities of Medicaid applications, offers expert assistance, and provides resources across all states to reduce stress and ensure financial stability for seniors and their families.
image: https://www.eldercareresourceplanning.org/wp-content/uploads/2021/03/cropped-eldercare-resource-planning-favicon-32x32.png
json_schemas:
- name: PostApiLeadsAddRequest
  property_count: 7
  slug: eldercareresourceplanning-org-post-api-leads-add-request
- name: PostApiLeadsAddResponse
  property_count: 3
  slug: eldercareresourceplanning-org-post-api-leads-add-response
jsonld:
- class_count: 2
  name: Eldercareresourceplanning Org Context
  property_count: 10
  slug: eldercareresourceplanning-org-context
layout: provider
modified: '2026-11-06'
name: Eldercare Resource Planning
nav: Providers
network: true
overview: 'Eldercare Resource Planning is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medicaid, Senior Care, Planning, and Family Support.


  The Eldercare Resource Planning catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eldercare Resource Planning''s developer surface includes documentation and 13 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Eldercare Resource Planning API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: eldercareresourceplanning-org-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 20.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eldercare Resource Planning Domain Security
  slug: eldercareresourceplanning-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eldercareresourceplanning-org
tags:
- Healthcare
- Medicaid
- Senior Care
- Planning
- Family Support
website: https://eldercareresourceplanning.org/
---
