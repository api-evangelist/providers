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
- description: API for BrandYourself services
  name: BrandYourself API
  slug: brandyourself-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/brandyourself/hosts/brandyourself-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brandyourself-hosts.yml
- group: other
  href: https://artifacts.apis.io/brandyourself/vendors/brandyourself-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brandyourself-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brandyourself.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brandyourself.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://brandyourself.com/press
- group: start
  title: ''
  type: Login
  url: https://brandyourself.com/login
- group: other
  title: ''
  type: Leadership
  url: https://brandyourself.com/team
- group: company
  title: ''
  type: Blog
  url: https://blog.brandyourself.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.brandyourself.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BrandYourself
- group: auth
  href: https://artifacts.apis.io/brandyourself/security/brandyourself-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandyourself-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandyourself.com
- group: commercial
  href: https://artifacts.apis.io/brandyourself/terms/brandyourself-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandyourself-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandyourself/privacy/brandyourself-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandyourself-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandyourself/eligibility/brandyourself-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandyourself-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brandyourself/ai-preferences/brandyourself-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brandyourself-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brandyourself/data-license/brandyourself-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brandyourself-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: Developers site provides documentation but no OpenAPI spec was found at common endpoints.
  evidence:
  - status: 404
    url: https://api.brandyourself.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: BrandYourself provides reputation management and online privacy services for individuals and businesses. Their platform offers tools to clean up negative Google results, remove personal data from data brokers, scan the dark web, and build personal branding. Over a million users rely on their software to protect their online presence and privacy.
layout: provider
modified: '2026-10-03'
name: Brandyourself
nav: Providers
network: true
overview: 'Brandyourself is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reputation, Privacy, Software-as-a-Service, and BrandYourself.


  Brandyourself''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brandyourself/brandyourself-2026-11-03T122509.png
security:
- kind: domain-security
  name: Brandyourself Domain Security
  slug: brandyourself-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brandyourself
tags:
- Reputation
- Privacy
- Software-as-a-Service
- BrandYourself
website: https://brandyourself.com
---
