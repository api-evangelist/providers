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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tag provides API-driven solutions for data integration and workflow automation as described on their developer portal.
  name: Tag API
  slug: tag-api
- description: 'FastAPI API: 4 operations.'
  name: FastAPI API
  slug: fastapi-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/tag/vendors/tag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tag-vendors.yml
- group: design
  href: https://artifacts.apis.io/tag/rules/tag-rules.yml
  title: ''
  type: Spectral
  url: rules/tag-rules.yml
- group: design
  href: https://artifacts.apis.io/tag/json-ld/tag-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tag-context.jsonld
- group: design
  href: https://artifacts.apis.io/tag/vocabulary/tag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tag-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tag/data-model/tag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tag-data-model.yml
- group: design
  href: https://artifacts.apis.io/tag/errors/tag-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tag-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tag/conformance/tag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tag-conformance.yml
- group: other
  href: https://artifacts.apis.io/tag/hosts/tag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tag-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamtag.com:443/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.teamtag.com:443/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamtag.com:443/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.teamtag.com:443/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.teamtag.com:443/
- group: company
  title: ''
  type: Website
  url: https://teamtag.com:443
- group: auth
  href: https://artifacts.apis.io/tag/security/tag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tag-domain-security.yml
created: '2026-12-14'
description: Tag is a technology company that provides API-driven solutions for data integration and workflow automation. The company focuses on delivering robust, scalable services that enable developers to connect disparate systems, manage data pipelines, and automate business processes. While detailed public information is limited, Tag positions itself as a partner for enterprises seeking to streamline operations through modern API architectures.
image: https://images.ctfassets.net/m8zwsu9tyucg/7jzYqWlL2Z1NyUWPgR7mpc/922ffe5db0d5cd28bcb42653e7d9a5e6/AspenLogoDark.svg
json_schemas:
- name: FormSubmission
  property_count: 1
  slug: tag-form-submission
- name: Event
  property_count: 0
  slug: tag-user-events-validation-event-validations-event
- name: Event
  property_count: 4
  slug: tag-user-events-validation-events-event
jsonld:
- class_count: 43
  name: Tag Context
  property_count: 70
  slug: tag-context
layout: provider
modified: '2026-12-14'
name: Tag
nav: Providers
network: true
overview: 'Tag publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FastAPI API, and 1 more. Tagged areas include Healthcare, Dental, Urgent Care, Pet Health, and Provider Support.


  The Tag catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tag''s developer surface includes support, documentation, and 13 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Tag API Rules
  rule_count: 34
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 4
  slug: tag-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tag Domain Security
  slug: tag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tag
tags:
- Healthcare
- Dental
- Urgent Care
- Pet Health
- Provider Support
website: https://teamtag.com:443
---
