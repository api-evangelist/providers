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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://savangard.com/career/job-offers/compliance-officer-for-it-regulations-k-m/
- group: other
  href: https://artifacts.apis.io/savangard/hosts/savangard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/savangard-hosts.yml
- group: other
  href: https://artifacts.apis.io/savangard/vendors/savangard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/savangard-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savangard.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savangard.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/savangard
- group: auth
  href: https://artifacts.apis.io/savangard/security/savangard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/savangard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/savangard/security/savangard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savangard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savangard.com/
- group: company
  title: ''
  type: Blog
  url: https://savangard.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://savangard.com/contact/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/savangard/workspace
- group: commercial
  href: https://artifacts.apis.io/savangard/terms/savangard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savangard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savangard/privacy/savangard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savangard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savangard/eligibility/savangard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savangard-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/savangard/data-license/savangard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savangard-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://savangard.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Savangard is an IT system integration company offering digital transformation, system integration, consulting, and outsourcing services. For over 20 years they have delivered solutions across demanding sectors, including open banking APIs and green energy platforms. Their portfolio includes products like Savangard Open Banking and Greenapi, and they provide extensive consulting and integration expertise to help organizations modernize their IT landscape.
layout: provider
modified: '2026-10-21'
name: IT system integration
nav: Providers
network: true
overview: 'IT system integration is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT, Integration, Consulting, and Open Banking.


  IT system integration''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savangard/savangard-2026-11-03T142743.png
security:
- kind: domain-security
  name: IT system integration Domain Security
  slug: savangard-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: IT system integration Trust Center
  slug: savangard-trust-center
  summary_line: ISO 27001
slug: savangard
tags:
- Company
- IT
- Integration
- Consulting
- Open Banking
- Digital Transformation
website: https://savangard.com/
---
