---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- baseURL: https://packback.co
  baseurl_source: spec
  description: Inquiry-based student discussion product with built-in AI coaching that helps students ask better questions and write stronger responses, plus automated moderation for instructors. Accessed by student
  name: Packback Questions / Discussions
  slug: questions-discussions
- baseURL: https://packback.co
  baseurl_source: spec
  description: Long-form writing and essay product (Writing, Deep Dives, Writing Lab) that gives students instant AI feedback on flow, structure, grammar, research quality, and formatting, with rubric-aligned AI-ass
  name: Packback Writing / Deep Dives
  slug: writing-deep-dives
- baseURL: https://packback.co
  baseurl_source: spec
  description: Packback's integration surface is the IMS Global LTI standard (1EdTech certified for LTI 1.0, 1.2, and 1.3 / LTI Advantage), providing single sign-on, deep linking, and gradebook/grade passback sync a
  name: Packback LTI Integration
  slug: lti-integration
artifact_total: 8
collections:
- collection_type: open
  name: Packback API
  slug: open-packback
common:
- group: auth
  href: https://artifacts.apis.io/packback/security/packback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packback-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packbackbooks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/packback
- group: company
  title: ''
  type: Website
  url: https://packback.co
- group: docs
  title: ''
  type: Documentation
  url: https://help.packback.co
- group: commercial
  href: https://artifacts.apis.io/packback/plans/packback-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packback-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/packback/rate-limits/packback-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packback-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packback/finops/packback-finops.yml
  title: ''
  type: FinOps
  url: finops/packback-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://packback.co/feed/
created: '2026-06-21'
description: Packback is an AI-powered instructional platform for higher education and K-12 that delivers real-time, formative feedback on student discussion and writing. Its products - Questions/Discussions, Writing and Deep Dives, and Originality - embed into a school's LMS through the IMS Global LTI standard rather than a public REST API.
finops:
- has_sources: true
  method: generated
  name: Packback Finops
  primary_unit: ''
  service_category: Education and Learning Technology
  slug: packback-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packback.png
layout: provider
modified: '2026-06-21'
name: Packback
nav: Providers
network: true
overview: 'Packback publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Questions / Discussions, Writing / Deep Dives, and LTI Integration. Tagged areas include Education, EdTech, Artificial Intelligence, Discussions, and Writing Feedback.


  Packback''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Packback Plans Pricing
  plan_count: 3
  slug: packback-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Packback Rate Limits
  slug: packback-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 18.4
      score: 3.1
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/packback/packback-2026-08-07T191240.png
security:
- kind: domain-security
  name: Packback Domain Security
  slug: packback-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: packback
tags:
- Education
- EdTech
- Artificial Intelligence
- Discussions
- Writing Feedback
- LTI
- LMS
website: https://packback.co
---
