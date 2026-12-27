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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for livestock data services, including identification, movement reporting, and analytics.
  name: Livestock Information API
  slug: livestock-information-api
- description: 'Livestock Information Ltd API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Livestock Information Ltd API
  slug: livestockinformation-org-uk-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/livestockinformation-org-uk/capabilities/livestockinformation-org-uk-capability-edges.yml
  title: Livestock Information Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/livestockinformation-org-uk-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/livestockinformation-org-uk/rules/livestockinformation-org-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/livestockinformation-org-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/livestockinformation-org-uk/json-ld/livestockinformation-org-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livestockinformation-org-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/livestockinformation-org-uk/vocabulary/livestockinformation-org-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livestockinformation-org-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/livestockinformation-org-uk/data-model/livestockinformation-org-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livestockinformation-org-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/livestockinformation-org-uk/conformance/livestockinformation-org-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livestockinformation-org-uk-conformance.yml
- group: other
  href: https://artifacts.apis.io/livestockinformation-org-uk/hosts/livestockinformation-org-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livestockinformation-org-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/livestockinformation-org-uk/vendors/livestockinformation-org-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livestockinformation-org-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livestockinformation-org-uk/security/livestockinformation-org-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livestockinformation-org-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livestockinformation.org.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.livestockinformation.org.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.livestockinformation.org.uk/documentation/tutorials
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livestockinformation.org.uk/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.livestockinformation.org.uk/terms-and-conditions
coverage:
  checked: '2026-11-09'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 404
    url: https://developers.livestockinformation.org.uk/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Livestock Information Ltd provides livestock data services in the UK, supporting government, industry and farmers with traceability, disease control, and analytics. The company operates under DEFRA and AHDB, offering unique identification, movement reporting, and a developer hub for API access. Their mission is to empower stakeholders through transparent data, driving innovation and productivity in agriculture.
json_schemas:
- name: GetV1ReviewholdingmovementrequestsResponse
  property_count: 3
  slug: livestockinformation-org-uk-get-v1-reviewholdingmovementrequests-response
- name: PostHoldingsValidholdingsRequest
  property_count: 7
  slug: livestockinformation-org-uk-post-holdings-validholdings-request
- name: PostV1CorrecttransferrequestsRequest
  property_count: 3
  slug: livestockinformation-org-uk-post-v1-correcttransferrequests-request
- name: PostV1ReviewholdingmovementrequestsRequest
  property_count: 3
  slug: livestockinformation-org-uk-post-v1-reviewholdingmovementrequests-request
- name: PostV1TransferrequestsRequest
  property_count: 3
  slug: livestockinformation-org-uk-post-v1-transferrequests-request
- name: PostV1UndorequestsRequest
  property_count: 2
  slug: livestockinformation-org-uk-post-v1-undorequests-request
jsonld:
- class_count: 14
  name: Livestockinformation Org Uk Context
  property_count: 9
  slug: livestockinformation-org-uk-context
layout: provider
modified: '2026-11-09'
name: Livestock Information Ltd
nav: Providers
network: true
overview: 'Livestock Information Ltd is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Livestock, Traceability, Data, Agriculture, and Government.


  The Livestock Information Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Livestock Information Ltd''s developer surface includes documentation and 13 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Livestock Information Ltd API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: livestockinformation-org-uk-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 22.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livestockinformation-org-uk/livestockinformation-org-uk-2026-12-08T225017.png
security:
- kind: domain-security
  name: Livestock Information Ltd Domain Security
  slug: livestockinformation-org-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: livestockinformation-org-uk
tags:
- Livestock
- Traceability
- Data
- Agriculture
- Government
- Industry
- Farmers
website: https://www.livestockinformation.org.uk/
---
