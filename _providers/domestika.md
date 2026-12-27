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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Domestika REST API at api.domestika.org is the internal backbone of the Domestika platform, providing access to course catalog listings, learner enrollment records, user profiles, community conten
  name: Domestika API
  slug: domestika-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/domestika/security/domestika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domestika-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.domestika.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.domestika.org/en/organizations
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/domestika
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/domestika
- group: company
  title: ''
  type: Blog
  url: https://www.domestika.org/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.domestika.org/en/organizations
- group: other
  title: ''
  type: X
  url: https://x.com/Domestika
- group: commercial
  href: https://artifacts.apis.io/domestika/plans/domestika-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domestika-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/domestika/rate-limits/domestika-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domestika-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/domestika/finops/domestika-finops.yml
  title: ''
  type: FinOps
  url: finops/domestika-finops.yml
- group: design
  href: https://artifacts.apis.io/domestika/json-ld/domestika-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/domestika-context.jsonld
created: 2026-06-13
description: Domestika is an online creative education platform that connects over 8 million creative professionals and learners with high-quality courses across illustration, design, photography, marketing, and more. The platform provides a REST API at api.domestika.org that powers its web and mobile applications, exposing course catalog data, user enrollment information, and community features. Domestika for Business extends the platform to organizations, enabling teams to purchase seat licenses and track learner progress through a management dashboard. Creative professionals and businesses can leverage Domestika's catalog and learner data to integrate creative skills development into their workflows and tooling.
finops:
- has_sources: false
  method: generated
  name: Domestika Finops
  primary_unit: ''
  service_category: ''
  slug: domestika-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/domestika.png
jsonld:
- class_count: 10
  name: Domestika Context
  property_count: 1
  slug: domestika-context
layout: provider
modified: '2026-06-13'
name: Domestika
nav: Providers
network: true
overview: 'Domestika is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Creative Education, E-Learning, Courses, Design, and Photography.


  The Domestika catalog on APIs.io includes 1 JSON-LD context.


  Domestika''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Domestika Plans Pricing
  plan_count: 6
  slug: domestika-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Domestika Rate Limits
  slug: domestika-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/domestika/domestika-2026-06-20T180145.png
security:
- kind: domain-security
  name: Domestika Domain Security
  slug: domestika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: domestika
tags:
- Creative Education
- E-Learning
- Courses
- Design
- Photography
- Illustration
- Enterprise Learning
- REST API
website: https://www.domestika.org
---
