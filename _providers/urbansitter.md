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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/urbansitter/security/urbansitter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbansitter-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.urbansitter.com
- group: company
  title: Blog
  type: Blog
  url: https://blog.urbansitter.com/
- group: operate
  title: Support
  type: Support
  url: https://support.urbansitter.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.urbansitter.com/pricing
- group: start
  title: Sign Up
  type: SignUp
  url: https://www.urbansitter.com/signup
- group: start
  title: Login
  type: Login
  url: https://www.urbansitter.com/login
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://blog.urbansitter.com/terms-of-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://blog.urbansitter.com/privacy-policy/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/UrbanSitter
- group: agent
  href: https://artifacts.apis.io/urbansitter/llms/urbansitter-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/urbansitter-llms.txt
- group: commercial
  href: https://artifacts.apis.io/urbansitter/terms/urbansitter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urbansitter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urbansitter/privacy/urbansitter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urbansitter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urbansitter/eligibility/urbansitter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urbansitter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/urbansitter/ai-preferences/urbansitter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/urbansitter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/urbansitter/data-license/urbansitter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/urbansitter-data-license.yml
created: '2026-07-17'
description: UrbanSitter is an online marketplace that connects families with trusted local caregivers, including babysitters, nannies, child care providers, daycares and preschools, tutors, pet sitters, senior caregivers, and household help. Operated by UrbanSitter, Inc., the platform lets parents browse caregiver profiles, read reviews from other families, compare pay rates, and book and pay sitters, while caregivers find and manage child care and home care jobs. UrbanSitter runs its platform on a private Spring Boot API (Swagger UI is IP-safelisted) and does not publish a public developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urbansitter.png
layout: provider
modified: '2026-07-21'
name: UrbanSitter
nav: Providers
network: true
overview: 'UrbanSitter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Babysitting, Marketplace, and Caregivers.


  UrbanSitter''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urbansitter/urbansitter-2026-09-02T165211.png
security:
- kind: domain-security
  name: UrbanSitter Domain Security
  slug: urbansitter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbansitter
tags:
- Company
- Childcare
- Babysitting
- Marketplace
- Caregivers
- Pet Care
- Senior Care
- Tutoring
website: https://www.urbansitter.com
---
