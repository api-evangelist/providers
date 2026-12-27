---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SkyPrep API as documented publicly: 81 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: SkyPrep API
  slug: skyprep-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/skyprep-com/capabilities/skyprep-com-capability-edges.yml
  title: SkyPrep Business Capability Map
  type: CapabilityMap
  url: capabilities/skyprep-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/skyprep-com/plans/skyprep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skyprep-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skyprep-com/rules/skyprep-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skyprep-com-rules.yml
- group: design
  href: https://artifacts.apis.io/skyprep-com/json-ld/skyprep-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skyprep-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/skyprep-com/vocabulary/skyprep-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skyprep-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/skyprep-com/data-model/skyprep-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skyprep-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://skyprep.com/lms/features/security/
- group: design
  href: https://artifacts.apis.io/skyprep-com/conformance/skyprep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skyprep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skyprep-com/llms/skyprep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyprep-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/skyprep-com/well-known/skyprep-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skyprep-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/skyprep-com/well-known/skyprep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyprep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skyprep-com/hosts/skyprep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skyprep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyprep-com/vendors/skyprep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skyprep-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/skyprep-com/packages/skyprep-com-packages.yml
  title: ''
  type: SDKs
  url: packages/skyprep-com-packages.yml
- group: build
  href: https://artifacts.apis.io/skyprep-com/packages/skyprep-com-packages.yml
  title: ''
  type: Packages
  url: packages/skyprep-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skyprep.com/
- group: auth
  title: ''
  type: Security
  url: https://skyprep.com/lms/features/security/
- group: company
  title: ''
  type: Blog
  url: https://skyprep.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://skyprep.com/solutions/employee-onboarding-software/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SkyPrep
- group: auth
  href: https://artifacts.apis.io/skyprep-com/security/skyprep-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/skyprep-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/skyprep-com/security/skyprep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyprep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skyprep.com
- group: docs
  title: ''
  type: Documentation
  url: https://skyprep.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://skyprep.com/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skyprep.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyprep.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://skyprep.com/lms/pricing/
- group: operate
  title: ''
  type: Support
  url: https://skyprep.com/contact/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://skyprep.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: SkyPrep provides an AI‑enhanced learning management system (LMS) that helps organizations deliver, track, and scale online training. The platform offers features such as automated onboarding, compliance training, AI‑driven content recommendations, virtual classrooms, and extensive analytics. SkyPrep serves enterprises across multiple industries, supporting millions of learners worldwide with customizable courses, integrations, and a robust API for developers.
image: https://skyprep.com/wp-content/themes/skyprep-boosthq/assets/img/homepage-redesign/skyprep-share.jpg
json_schemas:
- name: GetAdminApiAssignManagerToUserGroupResponse
  property_count: 12
  slug: skyprep-com-get-admin-api-assign-manager-to-user-group-response
- name: GetAdminApiGetManagerPermissionsFromUserGroupResponse
  property_count: 12
  slug: skyprep-com-get-admin-api-get-manager-permissions-from-user-group-response
- name: GetAdminApiUpdateManagerPermissionsInUserGroupResponse
  property_count: 12
  slug: skyprep-com-get-admin-api-update-manager-permissions-in-user-group-response
- name: PostAdminApiCreateUserGroupRequest
  property_count: 5
  slug: skyprep-com-post-admin-api-create-user-group-request
- name: PostAdminApiCreateUserRequest
  property_count: 16
  slug: skyprep-com-post-admin-api-create-user-request
- name: PostAdminApiUpdateUserRequest
  property_count: 13
  slug: skyprep-com-post-admin-api-update-user-request
jsonld:
- class_count: 111
  name: Skyprep Com Context
  property_count: 138
  slug: skyprep-com-context
layout: provider
modified: '2026-11-22'
name: SkyPrep
nav: Providers
network: true
overview: 'SkyPrep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LMS, Employee Onboarding, Compliance Training, Customer Training, and Partner Enablement.


  The SkyPrep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SkyPrep''s developer surface includes engineering blog, getting-started guide, documentation, API reference, pricing, support, and 23 more developer resources.'
plans:
- name: SkyPrep Plans Pricing
  plan_count: 2
  slug: skyprep-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SkyPrep API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: skyprep-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 18.4
      score: 26.7
      weight: 0.15
    base: 38.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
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
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SkyPrep Domain Security
  slug: skyprep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SkyPrep Trust Center
  slug: skyprep-com-trust-center
  summary_line: SOC 2, GDPR
slug: skyprep-com
tags:
- LMS
- Employee Onboarding
- Compliance Training
- Customer Training
- Partner Enablement
- Course Monetization
- AI Authoring
- Multi-Tenant
website: https://skyprep.com
---
