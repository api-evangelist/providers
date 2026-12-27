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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.webbeds.com/news/rss.xml
- group: other
  href: https://artifacts.apis.io/webbeds/hosts/webbeds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webbeds-hosts.yml
- group: other
  href: https://artifacts.apis.io/webbeds/vendors/webbeds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webbeds-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webbeds.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.webbeds.com/buyers/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webbeds.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.webbeds.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.webbeds.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.webbeds.com/about/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WebBeds
- group: auth
  href: https://artifacts.apis.io/webbeds/security/webbeds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webbeds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webbeds.com/
- group: commercial
  href: https://artifacts.apis.io/webbeds/terms/webbeds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webbeds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webbeds/privacy/webbeds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webbeds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webbeds/eligibility/webbeds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webbeds-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webbeds/data-license/webbeds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webbeds-data-license.yml
coverage:
  checked: 2026-09-23
  detail: No OpenAPI or other machine-readable contract found at standard endpoints.
  evidence:
  - status: timeout
    url: https://api.webbeds.com/openapi.json
  - status: 404
    url: https://webbeds.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-23'
description: WebBeds marketplace unites global supply with global demand, connecting hotels with travel buyers worldwide, making distribution simpler, smarter and more flexible. It operates a global B2B travel marketplace, offering hotels, resorts, and other accommodations to travel agencies and online travel agents through its API platform.
image: https://webbeds.sfo2.cdn.digitaloceanspaces.com/public/Uploads/Brand_Icons_Red_WB_200px200ppi__FocusFillWzEyMDAsNjMwLCJ5IiwyODVd.png
layout: provider
modified: '2026-10-06'
name: WebBeds
nav: Providers
network: true
overview: 'WebBeds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Marketplace, B2B, and Hospitality.


  WebBeds'' developer surface includes support and 15 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/webbeds/webbeds-2026-10-11T195540.png
security:
- kind: domain-security
  name: WebBeds Domain Security
  slug: webbeds-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webbeds
tags:
- Travel
- Marketplace
- B2B
- Hospitality
website: https://webbeds.com/
---
