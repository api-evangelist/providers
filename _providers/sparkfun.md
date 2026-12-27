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
- group: other
  href: https://artifacts.apis.io/sparkfun/hosts/sparkfun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkfun-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkfun/vendors/sparkfun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkfun-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sparkfun.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sparkfun.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.sparkfun.com/customer/account/login/referer/aHR0cHM6Ly93d3cuc3BhcmtmdW4uY29tLw~~/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sparkfun
- group: auth
  href: https://artifacts.apis.io/sparkfun/security/sparkfun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkfun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkfun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sparkfun.com/documentation
- group: operate
  title: ''
  type: Support
  url: https://www.sparkfun.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.sparkfun.com/
- group: company
  title: ''
  type: News
  url: https://news.sparkfun.com/
- group: commercial
  href: https://artifacts.apis.io/sparkfun/terms/sparkfun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sparkfun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sparkfun/privacy/sparkfun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sparkfun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sparkfun/eligibility/sparkfun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sparkfun-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sparkfun/data-license/sparkfun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sparkfun-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: SparkFun documentation pages are rendered via JavaScript and no machine‑readable OpenAPI or other contract could be retrieved.
  evidence:
  - status: 200
    url: https://www.sparkfun.com/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: SparkFun Electronics is a global retailer and distributor of electronic components, development boards, sensors, and accessories for makers, hobbyists, and engineers. They provide extensive product documentation, tutorials, and community support, enabling users to prototype and build electronic projects. The company also offers educational resources and a vibrant community forum for sharing ideas and troubleshooting.
layout: provider
modified: '2026-10-27'
name: SparkFun Electronics
nav: Providers
network: true
overview: 'SparkFun Electronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electronics, Retail, Maker, Education, and Community.


  SparkFun Electronics'' developer surface includes documentation, support, product news, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 16.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/sparkfun/sparkfun-2026-11-03T143612.png
security:
- kind: domain-security
  name: SparkFun Electronics Domain Security
  slug: sparkfun-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sparkfun
tags:
- Electronics
- Retail
- Maker
- Education
- Community
website: https://www.sparkfun.com/
---
