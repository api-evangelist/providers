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
api_count: 1
apis:
- baseURL: https://api.grigora.co
  baseurl_source: declared
  description: 'Grigora API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Grigora API
  slug: grigora-co-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/grigora-co/capabilities/grigora-co-capability-edges.yml
  title: Grigora Business Capability Map
  type: CapabilityMap
  url: capabilities/grigora-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/grigora-co/plans/grigora-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grigora-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grigora-co/rules/grigora-co-rules.yml
  title: ''
  type: Spectral
  url: rules/grigora-co-rules.yml
- group: design
  href: https://artifacts.apis.io/grigora-co/json-ld/grigora-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grigora-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/grigora-co/vocabulary/grigora-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grigora-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grigora-co/data-model/grigora-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grigora-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/grigora-co/conformance/grigora-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grigora-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grigora-co/llms/grigora-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grigora-co-llms.txt
- group: other
  href: https://artifacts.apis.io/grigora-co/hosts/grigora-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grigora-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/grigora-co/vendors/grigora-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grigora-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grigora.co/terms
- group: operate
  title: ''
  type: Support
  url: https://help.grigora.co
- group: operate
  title: ''
  type: Roadmap
  url: https://www.grigora.co/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grigora.co/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.grigora.co/team/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.grigora.co/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.grigora.co/getting-started
- group: auth
  href: https://artifacts.apis.io/grigora-co/security/grigora-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grigora-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grigora.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://build.grigora.co/
- group: docs
  title: ''
  type: Documentation
  url: https://help.grigora.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grigora.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.grigora.co/blog/
- group: start
  title: ''
  type: SignUp
  url: https://build.grigora.co/sign-up/
- group: other
  title: ''
  type: x-coverage
  url: https://help.grigora.co/developers/api-reference
created: '2026-11-10'
description: Grigora is an all-in-one CMS offering seamless website and blog creation, robust security, and endless customization options. It enables users to build, customize, and grow an online audience while also providing e‑commerce capabilities. The platform markets itself as a solution to create, customize, and conquer digital presence for businesses and creators alike.
image: https://www.grigora.co/thumbnails/home.png
json_schemas:
- name: PostCmsPostCreateRequest
  property_count: 12
  slug: grigora-co-post-cms-post-create-request
- name: PostCmsPostCreateResponse
  property_count: 3
  slug: grigora-co-post-cms-post-create-response
- name: PostCmsPostDeleteResponse
  property_count: 3
  slug: grigora-co-post-cms-post-delete-response
- name: PostCmsPostPublishResponse
  property_count: 3
  slug: grigora-co-post-cms-post-publish-response
- name: PostCmsPostUpdateRequest
  property_count: 4
  slug: grigora-co-post-cms-post-update-request
- name: PostCmsPostUpdateResponse
  property_count: 3
  slug: grigora-co-post-cms-post-update-response
jsonld:
- class_count: 11
  name: Grigora Co Context
  property_count: 16
  slug: grigora-co-context
layout: provider
modified: '2026-11-10'
name: Grigora
nav: Providers
network: true
overview: 'Grigora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Website Builder, E-Commerce, Marketing, and Content Management.


  The Grigora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grigora''s developer surface includes support, changelog, getting-started guide, documentation, pricing, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Grigora Plans Pricing
  plan_count: 4
  slug: grigora-co-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Grigora API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: grigora-co-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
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
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grigora-co/grigora-co-2026-12-08T213326.png
security:
- kind: domain-security
  name: Grigora Domain Security
  slug: grigora-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grigora-co
tags:
- CMS
- Website Builder
- E-Commerce
- Marketing
- Content Management
website: https://www.grigora.co/
---
