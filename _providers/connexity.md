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
  href: https://artifacts.apis.io/connexity/hosts/connexity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connexity-hosts.yml
- group: other
  href: https://artifacts.apis.io/connexity/vendors/connexity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connexity-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connexity.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://publisher.connexity.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.connexity.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Connexity
- group: auth
  href: https://artifacts.apis.io/connexity/security/connexity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connexity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connexity.com/
- group: other
  href: https://artifacts.apis.io/connexity/privacy/connexity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connexity-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://account.connexity.com/mcp
  - status: 401
    url: https://merchant.connexity.com/mcp
  - status: 200
    url: https://www.connexity.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Connexity provides a suite of digital marketing and data-driven advertising solutions that help online retailers and brands acquire, engage, and retain customers. Leveraging a robust network of affiliate partners and sophisticated analytics, Connexity enables performance-based campaigns, audience targeting, and real-time reporting. The platform integrates with e-commerce sites, search engines, and social media to optimize ad spend and drive measurable ROI. Founded in 2004, the company continues to innovate in the affiliate marketing space, offering APIs for product feeds, transaction tracking, and partner management.
layout: provider
modified: '2026-10-21'
name: Connexity
nav: Providers
network: true
overview: 'Connexity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Affiliates, and Data Analytics.


  Connexity''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connexity/connexity-2026-11-03T125131.png
security:
- kind: domain-security
  name: Connexity Domain Security
  slug: connexity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: connexity
tags:
- Company
- Marketing
- Advertising
- Affiliates
- Data Analytics
website: https://www.connexity.com/
---
