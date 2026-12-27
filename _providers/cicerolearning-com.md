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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Cicero Learning platform
  name: Cicero Learning API
  slug: cicero-learning-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cicerolearning-com/llms/cicerolearning-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cicerolearning-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cicerolearning-com/well-known/cicerolearning-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cicerolearning-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cicerolearning-com/hosts/cicerolearning-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cicerolearning-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cicerolearning-com/vendors/cicerolearning-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cicerolearning-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cicerolearning-com/security/cicerolearning-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cicerolearning-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cicerolearning.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://cicerolearning.com/book-a-consult
- group: operate
  title: ''
  type: Support
  url: https://cicerolearning.com/contact
- group: company
  title: ''
  type: Blog
  url: https://cicerolearning.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cicerolearning.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cicerolearning.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cicerolearning-com/terms/cicerolearning-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cicerolearning-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cicerolearning-com/privacy/cicerolearning-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cicerolearning-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cicerolearning-com/eligibility/cicerolearning-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cicerolearning-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cicerolearning-com/ai-preferences/cicerolearning-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cicerolearning-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cicerolearning-com/data-license/cicerolearning-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cicerolearning-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 307
    url: https://admin.cicerolearning.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Cicero Learning provides personalized one-to-one online tutoring for homeschoolers, worldschoolers, and students seeking flexible education. With over 150 teachers across 14 time zones, they offer accredited courses from primary through high school, including AP and college prep. The platform matches each student with a dedicated teacher, tailoring lessons to individual goals and schedules, and supports microschools and homeschooling curricula.
image: https://cicerolearning.com/og-default.jpg
layout: provider
modified: '2026-11-03'
name: Cicero Learning
nav: Providers
network: true
overview: 'Cicero Learning is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Tutoring, Homeschool, Worldschooling, and Personalized Learning.


  Cicero Learning''s developer surface includes getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cicerolearning-com/cicerolearning-com-2026-12-08T200037.png
security:
- kind: domain-security
  name: Cicero Learning Domain Security
  slug: cicerolearning-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cicerolearning-com
tags:
- Education
- Tutoring
- Homeschool
- Worldschooling
- Personalized Learning
website: https://cicerolearning.com/
---
