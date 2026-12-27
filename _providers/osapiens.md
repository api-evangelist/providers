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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST-based API for EUDR supplier data integration
  name: osapiens Supplier Portal API
  slug: osapiens-supplier-portal-api
- description: Osapiens API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Osapiens API
  slug: osapiens-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/osapiens/rules/osapiens-rules.yml
  title: ''
  type: Spectral
  url: rules/osapiens-rules.yml
- group: design
  href: https://artifacts.apis.io/osapiens/json-ld/osapiens-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osapiens-context.jsonld
- group: design
  href: https://artifacts.apis.io/osapiens/vocabulary/osapiens-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osapiens-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/osapiens/data-model/osapiens-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osapiens-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.osapiens.com/
- group: design
  href: https://artifacts.apis.io/osapiens/conformance/osapiens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osapiens-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osapiens/llms/osapiens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osapiens-llms.txt
- group: agent
  href: https://artifacts.apis.io/osapiens/well-known/osapiens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osapiens-well-known.yml
- group: other
  href: https://artifacts.apis.io/osapiens/hosts/osapiens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osapiens-hosts.yml
- group: other
  href: https://artifacts.apis.io/osapiens/vendors/osapiens-vendors.yml
  title: ''
  type: Vendors
  url: vendors/osapiens-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osapiens.com/en/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://osapiens.com/en/events-webinars/lab-sessions/2026/register-dpp-olab
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.osapiens.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://osapiens.com/media/files/customer-case-studies/osapiens-case-study-procaffe-en
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.osapiens.com/supplier-portal/docs/eudr-quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.osapiens.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osapiens
- group: auth
  href: https://artifacts.apis.io/osapiens/security/osapiens-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/osapiens-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/osapiens/security/osapiens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osapiens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osapiens.com
created: '2026-12-18'
description: Osapiens provides an AI-powered platform that connects compliance and supplier intelligence on a shared data layer, enabling organizations to meet operational obligations and regulatory requirements efficiently. Trusted by thousands of companies worldwide, the osapiens HUB consolidates data, automates compliance workflows, and offers actionable insights across the supply chain.
json_schemas:
- name: GetApiV1EudrsupplierInforequestListResponse
  property_count: 16
  slug: osapiens-get-api-v1-eudrsupplier-inforequest-list-response
- name: PostApiV1BuyerEudrassessmentFindRequest
  property_count: 6
  slug: osapiens-post-api-v1-buyer-eudrassessment-find-request
- name: PostApiV1BuyerEudrassessmentReportRequest
  property_count: 7
  slug: osapiens-post-api-v1-buyer-eudrassessment-report-request
- name: PostApiV1EudrsupplierBatchRequest
  property_count: 5
  slug: osapiens-post-api-v1-eudrsupplier-batch-request
- name: PostApiV1EudrsupplierInforequestRequest
  property_count: 9
  slug: osapiens-post-api-v1-eudrsupplier-inforequest-request
- name: PostApiV1EudrsupplierPlotRequest
  property_count: 5
  slug: osapiens-post-api-v1-eudrsupplier-plot-request
jsonld:
- class_count: 15
  name: Osapiens Context
  property_count: 44
  slug: osapiens-context
layout: provider
modified: '2026-12-18'
name: Osapiens
nav: Providers
network: true
overview: 'Osapiens is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Compliance, Supplier Intelligence, and Data Platform.


  The Osapiens catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Osapiens'' developer surface includes signup flow, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Osapiens API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: osapiens-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.15
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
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
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Osapiens Domain Security
  slug: osapiens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Osapiens Trust Center
  slug: osapiens-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: osapiens
tags:
- Company
- Artificial Intelligence
- Compliance
- Supplier Intelligence
- Data Platform
website: https://osapiens.com
---
