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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API exposing endpoints for reports, dashboards, stories, users and administration features.
  name: Yellowfin REST API
  slug: yellowfin-rest-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.yellowfinbi.com/company/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.yellowfinbi.com/company/blog/feed
- group: operate
  href: https://artifacts.apis.io/yellowfinbi/changelog/yellowfinbi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yellowfinbi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/yellowfinbi/llms/yellowfinbi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yellowfinbi-llms.txt
- group: agent
  href: https://artifacts.apis.io/yellowfinbi/well-known/yellowfinbi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yellowfinbi-well-known.yml
- group: other
  href: https://artifacts.apis.io/yellowfinbi/hosts/yellowfinbi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yellowfinbi-hosts.yml
- group: other
  href: https://artifacts.apis.io/yellowfinbi/vendors/yellowfinbi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yellowfinbi-vendors.yml
- group: build
  href: https://artifacts.apis.io/yellowfinbi/packages/yellowfinbi-packages.yml
  title: ''
  type: SDKs
  url: packages/yellowfinbi-packages.yml
- group: build
  href: https://artifacts.apis.io/yellowfinbi/packages/yellowfinbi-packages.yml
  title: ''
  type: Packages
  url: packages/yellowfinbi-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.yellowfinbi.com/evaluation-guide/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.yellowfinbi.com/resources-tags/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.yellowfinbi.com/company/newsroom
- group: start
  title: ''
  type: Login
  url: https://community.yellowfinbi.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.yellowfinbi.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.yellowfinbi.com/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://www.yellowfinbi.com/suite/mobile-bi/setup/form
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YellowfinBI
- group: auth
  href: https://artifacts.apis.io/yellowfinbi/security/yellowfinbi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yellowfinbi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yellowfinbi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.yellowfinbi.com/space/yfcurrent/2200018/REST+API
- group: company
  title: ''
  type: Blog
  url: https://www.yellowfinbi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yellowfinbi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.yellowfinbi.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yellowfinbi.com/privacy
- group: other
  href: https://artifacts.apis.io/yellowfinbi/privacy/yellowfinbi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yellowfinbi-privacy-policy.yml
coverage:
  checked: '2026-10-02'
  detail: The provider's documentation is markdown pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://wiki.yellowfinbi.com/space/yfcurrent/2200018/REST%20API
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-02'
description: Yellowfin provides an embedded analytics and business intelligence platform that enables organizations to create interactive dashboards, reports, and data stories. Its public REST API lets developers integrate content, manage users, and embed analytics into their own applications, supporting a range of data visualisation and storytelling capabilities.
image: https://www.yellowfinbi.com/assets/files/2024/06/cropped-YF-Digital-Badge-2024-FINAL-1.png
layout: provider
modified: '2026-10-06'
name: Yellowfin
nav: Providers
network: true
overview: 'Yellowfin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Business Intelligence, Embedded, and Data Visualization.


  Yellowfin''s developer surface includes engineering blog, changelog, getting-started guide, documentation, pricing, support, and 19 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 26.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.61
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 26.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yellowfinbi/yellowfinbi-2026-10-11T194924.png
security:
- kind: domain-security
  name: Yellowfin Domain Security
  slug: yellowfinbi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yellowfinbi
tags:
- Company
- Analytics
- Business Intelligence
- Embedded
- Data Visualization
website: https://www.yellowfinbi.com/
---
