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
- description: 'LearnDash API as documented publicly: 80 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: LearnDash API
  slug: learndash-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/learndash/capabilities/learndash-capability-edges.yml
  title: LearnDash Business Capability Map
  type: CapabilityMap
  url: capabilities/learndash-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/learndash/plans/learndash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/learndash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/learndash/rules/learndash-rules.yml
  title: ''
  type: Spectral
  url: rules/learndash-rules.yml
- group: design
  href: https://artifacts.apis.io/learndash/json-ld/learndash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/learndash-context.jsonld
- group: design
  href: https://artifacts.apis.io/learndash/vocabulary/learndash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/learndash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/learndash/data-model/learndash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/learndash-data-model.yml
- group: design
  href: https://artifacts.apis.io/learndash/conformance/learndash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/learndash-conformance.yml
- group: other
  href: https://artifacts.apis.io/learndash/hosts/learndash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learndash-hosts.yml
- group: other
  href: https://artifacts.apis.io/learndash/vendors/learndash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learndash-vendors.yml
- group: build
  href: https://artifacts.apis.io/learndash/packages/learndash-packages.yml
  title: ''
  type: SDKs
  url: packages/learndash-packages.yml
- group: build
  href: https://artifacts.apis.io/learndash/packages/learndash-packages.yml
  title: ''
  type: Packages
  url: packages/learndash-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.learndash.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.learndash.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.learndash.com/pricing-and-purchase/
- group: company
  title: ''
  type: Blog
  url: https://www.learndash.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.learndash.com/
- group: auth
  href: https://artifacts.apis.io/learndash/security/learndash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learndash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learndash.com/
coverage:
  checked: '2026-11-16'
  detail: The developer portal at https://developers.learndash.com/ provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://developers.learndash.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: LearnDash is a leading WordPress LMS plugin that enables educators and businesses to create, sell, and manage online courses. It offers features such as drip‑feed content, quizzes, certificates, assignments, and robust reporting, all hosted on the user’s own WordPress site. LearnDash integrates with popular tools like WooCommerce, Stripe, and Zapier, providing flexible monetization and automation options for e‑learning providers.
json_schemas:
- name: GetLdlmsV2LdlmsV2SfwdAssignmentResponse
  property_count: 1
  slug: learndash-get-ldlms-v2-ldlms-v2-sfwd-assignment-response
- name: GetLearndashV1LdlmsV2SfwdAssignmentResponse
  property_count: 1
  slug: learndash-get-learndash-v1-ldlms-v2-sfwd-assignment-response
- name: PostLdlmsV2LdlmsV2SfwdAssignmentIdRequest
  property_count: 1
  slug: learndash-post-ldlms-v2-ldlms-v2-sfwd-assignment-id-request
- name: PostLdlmsV2LdlmsV2SfwdAssignmentIdResponse
  property_count: 1
  slug: learndash-post-ldlms-v2-ldlms-v2-sfwd-assignment-id-response
- name: PostLearndashV1LdlmsV2SfwdAssignmentIdRequest
  property_count: 1
  slug: learndash-post-learndash-v1-ldlms-v2-sfwd-assignment-id-request
- name: PostLearndashV1LdlmsV2SfwdAssignmentIdResponse
  property_count: 1
  slug: learndash-post-learndash-v1-ldlms-v2-sfwd-assignment-id-response
jsonld:
- class_count: 8
  name: Learndash Context
  property_count: 2
  slug: learndash-context
layout: provider
modified: '2026-11-16'
name: LearnDash
nav: Providers
network: true
overview: 'LearnDash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LMS, WordPress, E-Learning, Education, and Software-as-a-Service.


  The LearnDash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LearnDash''s developer surface includes pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: LearnDash Plans Pricing
  plan_count: 5
  slug: learndash-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: LearnDash API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 5
  slug: learndash-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 28.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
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
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/learndash/learndash-2026-12-08T224222.png
security:
- kind: domain-security
  name: LearnDash Domain Security
  slug: learndash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: learndash
tags:
- LMS
- WordPress
- E-Learning
- Education
- Software-as-a-Service
website: https://learndash.com/
---
