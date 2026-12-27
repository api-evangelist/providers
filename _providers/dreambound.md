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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dreambound/security/dreambound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreambound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreambound.com
- group: company
  title: ''
  type: About
  url: https://dreambound.com/about
- group: company
  title: ''
  type: Blog
  url: https://dreambound.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreambound.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreambound.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://school.dreambound.com/
- group: commercial
  href: https://artifacts.apis.io/dreambound/terms/dreambound-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dreambound-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dreambound/privacy/dreambound-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreambound-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dreambound/eligibility/dreambound-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dreambound-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dreambound/ai-preferences/dreambound-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dreambound-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dreambound/data-license/dreambound-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dreambound-data-license.yml
created: '2026-07-17'
description: Dreambound is a career and technical education marketplace that helps job seekers discover, compare, and enroll in vocational training programs across healthcare, technology, business, and the skilled trades. The platform aggregates thousands of schools and hundreds of programs, letting students filter by location, schedule, format (online, hybrid, or in person), and price, with enrollment coaches guiding them into certifications such as certified nursing assistant, medical billing, phlebotomy, and sterile processing. The service is free for students and monetizes through schools and workforce partners who list and advertise their programs. Backed by Union Square Ventures, Collaborative Fund, and 8VC, Dreambound is added to the API Evangelist network as a company profile; it does not currently publish a public developer program, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dreambound.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dreambound.com over HTTP.
  name: Dreambound MCP Server
  slug: dreambound
modified: '2026-07-18'
name: Dreambound
nav: Providers
network: true
overview: 'Dreambound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Workforce Development, and Career Training.


  Dreambound''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dreambound/dreambound-2026-07-25T212355.png
security:
- kind: domain-security
  name: Dreambound Domain Security
  slug: dreambound-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dreambound
tags:
- Company
- Education
- EdTech
- Workforce Development
- Career Training
- Vocational Education
- Marketplace
- Healthcare Training
website: https://dreambound.com
---
