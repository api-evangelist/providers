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
- description: Chronograph provides a developer API for portfolio monitoring and data management.
  name: Chronograph API
  slug: chronograph-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.chronograph.pe/category/blog/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.chronograph.pe/
- group: auth
  href: https://artifacts.apis.io/chronograph/well-known/chronograph-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chronograph-status-security.txt
- group: agent
  href: https://artifacts.apis.io/chronograph/well-known/chronograph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chronograph-well-known.yml
- group: other
  href: https://artifacts.apis.io/chronograph/hosts/chronograph-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chronograph-hosts.yml
- group: other
  href: https://artifacts.apis.io/chronograph/vendors/chronograph-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chronograph-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chronograph.pe/
- group: company
  title: ''
  type: Newsroom
  url: https://www.chronograph.pe/category/news/
- group: auth
  href: https://artifacts.apis.io/chronograph/security/chronograph-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chronograph-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chronograph/security/chronograph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chronograph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chronograph.pe/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chronograph
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chronograph.pe/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/chronograph/workspace
- group: other
  href: https://artifacts.apis.io/chronograph/privacy/chronograph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chronograph-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.chronograph.pe/
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Chronograph provides cloud‑based portfolio monitoring, analytics, data management and reporting solutions for private equity and other private capital investors. Their platform automates data collection, valuation, ESG tracking and API connectivity, enabling limited and general partners to streamline portfolio oversight and investor communications.
image: https://www.chronograph.pe/wp-content/uploads/2022/09/fahrul-azmi-XZc4f2XZc84-unsplash-1.jpg
layout: provider
modified: '2026-10-08'
name: Chronograph
nav: Providers
network: true
overview: 'Chronograph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Portfolio Monitoring, Analytics, and Data Management.


  Chronograph''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 28.6
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chronograph/chronograph-2026-11-03T124121.png
security:
- kind: domain-security
  name: Chronograph Domain Security
  slug: chronograph-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Chronograph Trust Center
  slug: chronograph-trust-center
  summary_line: SOC 2
slug: chronograph
tags:
- Company
- Private Equity
- Portfolio Monitoring
- Analytics
- Data Management
website: https://www.chronograph.pe/
---
