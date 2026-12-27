---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/begonia-pro/hosts/begonia-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/begonia-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/begonia-pro/vendors/begonia-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/begonia-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/begonia-pro/security/begonia-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/begonia-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://begonia.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://www.begonia.pro/en
- group: company
  title: ''
  type: Blog
  url: https://www.begonia.pro/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.begonia.pro/en/guides
- group: start
  title: ''
  type: SignUp
  url: https://www.begonia.pro/en/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.begonia.pro/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.begonia.pro/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/begonia-pro/terms/begonia-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/begonia-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/begonia-pro/privacy/begonia-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/begonia-pro-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/begonia-pro/data-license/begonia-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/begonia-pro-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Begonia.pro provides marketing tools but does not publish a public developer program or API.
  evidence:
  - status: 200
    url: https://www.begonia.pro/en
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: 'Simplifying Local SEO for Small Businesses: Our Mission Begonia.pro was born to help local shop owners, artisans and freelancers improve online visibility, attract more customers, and increase revenue. The platform offers easy-to-use tools optimized for smartphones, providing fast rankings without hours of work. Founded by Antoine Frankart with 15 years of web and communication experience, Begonia.pro aims to make web marketing accessible and effective.'
image: https://www.begonia.pro/img/begonia-og-img.png
layout: provider
modified: '2026-11-02'
name: Begonia.pro
nav: Providers
network: true
overview: 'Begonia.pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Local, Artificial Intelligence, Small Business, and Marketing.


  Begonia.pro''s developer surface includes documentation, engineering blog, getting-started guide, signup flow, and 9 more developer resources.'
plans:
- name: Begonia.pro Plans Pricing
  plan_count: 0
  slug: begonia-pro-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Begonia.pro Rate Limits
  slug: begonia-pro-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Begonia.pro Authentication
  slug: begonia-pro-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Begonia.pro Domain Security
  slug: begonia-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: begonia-pro
tags:
- SEO
- Local
- Artificial Intelligence
- Small Business
- Marketing
- Company
website: https://begonia.pro/
---
