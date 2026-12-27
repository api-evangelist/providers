---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Reperio Health services (details not publicly machine‑readable).
  name: Reperio Health API
  slug: reperio-health-api-2
- description: Reperio Health API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Reperio Health API
  slug: reperio-health-api
artifact_total: 13
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: operate
  href: https://artifacts.apis.io/reperio-health/rate-limits/reperio-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reperio-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/reperio-health/rules/reperio-health-rules.yml
  title: ''
  type: Spectral
  url: rules/reperio-health-rules.yml
- group: design
  href: https://artifacts.apis.io/reperio-health/json-ld/reperio-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reperio-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/reperio-health/vocabulary/reperio-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reperio-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reperio-health/data-model/reperio-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reperio-health-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reperio-health/changelog/reperio-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reperio-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/reperio-health/conventions/reperio-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reperio-health-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reperio-health/authentication/reperio-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reperio-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/reperio-health/conformance/reperio-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reperio-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/reperio-health/hosts/reperio-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reperio-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/reperio-health/vendors/reperio-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reperio-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.reperiohealth.com/company/press/
- group: company
  title: ''
  type: Blog
  url: https://www.reperiohealth.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReperioHealth
- group: auth
  href: https://artifacts.apis.io/reperio-health/security/reperio-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reperio-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reperiohealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reperiohealth.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reperiohealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reperiohealth.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://reperiohealth.zendesk.com/hc/en-us
coverage:
  checked: '2026-12-20'
  detail: API reference page returns error and no OpenAPI spec is publicly available.
  evidence:
  - status: error
    url: https://www.reperiohealth.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Reperio Health is a healthcare technology company offering at‑home preventive checkups and medical services through its ReperioCare® and ReperioKit® platforms. It serves employers, individuals, health plans, and providers, providing resources such as case studies, investment calculators, and a blog. The company emphasizes transparency with good‑faith cost estimates and maintains privacy and security policies for its users.
image: https://www.reperiohealth.com/wp-content/uploads/2026/12/ReperioCare-Open-Graph-image.jpg
json_schemas:
- name: GetV2DealsResponse
  property_count: 2
  slug: reperio-health-get-v2-deals-response
- name: GetV2LeadsResponse
  property_count: 2
  slug: reperio-health-get-v2-leads-response
- name: PostV2DealsUpsertResponse
  property_count: 2
  slug: reperio-health-post-v2-deals-upsert-response
- name: PostV2LeadsResponse
  property_count: 2
  slug: reperio-health-post-v2-leads-response
- name: PostV2LeadsUpsertResponse
  property_count: 2
  slug: reperio-health-post-v2-leads-upsert-response
- name: PutV2DealsIdRequest
  property_count: 16
  slug: reperio-health-put-v2-deals-id-request
jsonld:
- class_count: 63
  name: Reperio Health Context
  property_count: 75
  slug: reperio-health-context
layout: provider
modified: '2026-12-20'
name: Reperio Health
nav: Providers
network: true
overview: 'Reperio Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Technology, At-Home Care, Medical Services, and Reperio Care.


  The Reperio Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reperio Health''s developer surface includes getting-started guide, changelog, authentication, engineering blog, documentation, support, and 15 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 15
  name: Reperio Health Rate Limits
  slug: reperio-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Reperio Health API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: reperio-health-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 33.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reperio Health Authentication
  slug: reperio-health-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Reperio Health Domain Security
  slug: reperio-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reperio-health
tags:
- Healthcare
- Technology
- At-Home Care
- Medical Services
- Reperio Care
website: https://www.reperiohealth.com/
---
