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
api_count: 1
apis:
- description: 'Widewail API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Widewail API
  slug: widewail-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/widewail/capabilities/widewail-capability-edges.yml
  title: Widewail Business Capability Map
  type: CapabilityMap
  url: capabilities/widewail-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/widewail/plans/widewail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/widewail-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/widewail/rules/widewail-rules.yml
  title: ''
  type: Spectral
  url: rules/widewail-rules.yml
- group: design
  href: https://artifacts.apis.io/widewail/json-ld/widewail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/widewail-context.jsonld
- group: design
  href: https://artifacts.apis.io/widewail/vocabulary/widewail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/widewail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/widewail/data-model/widewail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/widewail-data-model.yml
- group: design
  href: https://artifacts.apis.io/widewail/conformance/widewail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/widewail-conformance.yml
- group: other
  href: https://artifacts.apis.io/widewail/hosts/widewail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/widewail-hosts.yml
- group: other
  href: https://artifacts.apis.io/widewail/vendors/widewail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/widewail-vendors.yml
- group: build
  href: https://artifacts.apis.io/widewail/packages/widewail-packages.yml
  title: ''
  type: SDKs
  url: packages/widewail-packages.yml
- group: build
  href: https://artifacts.apis.io/widewail/packages/widewail-packages.yml
  title: ''
  type: Packages
  url: packages/widewail-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.widewail.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.widewail.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.widewail.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.widewail.com/hubspot-integration-setup-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Widewail
- group: auth
  href: https://artifacts.apis.io/widewail/security/widewail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/widewail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.widewail.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.widewail.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.widewail.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.widewail.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.widewail.com/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://developer.widewail.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Widewail is a customer intelligence platform built exclusively for automotive retail. It aggregates review-based data, provides real-time reputation management, and delivers actionable insights to dealerships, OEMs, and groups, helping them improve customer experience and drive sales. The SaaS solution offers modules such as Platform Overview, Customer Clarity, Widewail Index, Signal, and Response, alongside resources like podcasts, newsletters, and live events.
image: https://www.widewail.com/hubfs/homepage%20featured%20image.png
json_schemas:
- name: GetLocationsResponse
  property_count: 3
  slug: widewail-get-locations-response
- name: GetReviewsResponse
  property_count: 17
  slug: widewail-get-reviews-response
- name: PostLeadsRequest
  property_count: 7
  slug: widewail-post-leads-request
- name: PostLeadsResponse
  property_count: 5
  slug: widewail-post-leads-response
jsonld:
- class_count: 4
  name: Widewail Context
  property_count: 23
  slug: widewail-context
layout: provider
modified: '2026-11-16'
name: Widewail
nav: Providers
network: true
overview: 'Widewail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Customer Intelligence, Software-as-a-Service, and Reputation Management.


  The Widewail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Widewail''s developer surface includes changelog, engineering blog, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: Widewail Plans Pricing
  plan_count: 3
  slug: widewail-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Widewail API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: widewail-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 33.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 23.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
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
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Widewail Domain Security
  slug: widewail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: widewail
tags:
- Company
- Automotive
- Customer Intelligence
- Software-as-a-Service
- Reputation Management
website: https://www.widewail.com/
---
