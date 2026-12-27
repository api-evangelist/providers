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
  href: https://artifacts.apis.io/teralytics/hosts/teralytics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teralytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/teralytics/vendors/teralytics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teralytics-vendors.yml
- group: build
  href: https://artifacts.apis.io/teralytics/packages/teralytics-packages.yml
  title: ''
  type: SDKs
  url: packages/teralytics-packages.yml
- group: build
  href: https://artifacts.apis.io/teralytics/packages/teralytics-packages.yml
  title: ''
  type: Packages
  url: packages/teralytics-packages.yml
- group: auth
  href: https://artifacts.apis.io/teralytics/security/teralytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teralytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teralytics.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teralytics.net/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teralytics.net/public-dashboard-terms/
- group: company
  title: ''
  type: Blog
  url: https://teralytics.net/knowledge-hub/
- group: operate
  title: ''
  type: Contact
  url: https://teralytics.net/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teralytics
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://teralytics.net/privacy-notice/
coverage:
  checked: '2026-12-24'
  detail: teralytics.net is a WordPress marketing site for the Matrix and Flow mobility-analytics products whose only calls to action ("Sign up for free", "Contact Sales") lead to /contact-us, with no developer, API or docs pages in its sitemap and no contract on api.teralytics.net or in the teralytics GitHub org.
  evidence:
  - status: 200
    url: https://teralytics.net/
  - status: 200
    url: https://teralytics.net/wp-sitemap-posts-page-1.xml
  - status: 404
    url: https://teralytics.net/products/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Teralytics provides a platform that delivers mobility data products such as Flow, which supplies ridership and on‑time performance metrics for transit lines and stations, and Matrix, which offers zone‑to‑zone origin‑destination demand broken down by transport mode. The platform is used by transport operators, planners and modelers to inform service optimization, demand management, and transportation model calibration. It enables users to analyze travel patterns and integrate data into planning and simulation tools.
layout: provider
modified: '2026-12-24'
name: Teralytics
nav: Providers
network: true
overview: 'Teralytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobility, Transportation Planning, Transit Analytics, Origin‑Destination Data, and Transport Modeling.


  Teralytics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teralytics Domain Security
  slug: teralytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teralytics
tags:
- Mobility
- Transportation Planning
- Transit Analytics
- Origin‑Destination Data
- Transport Modeling
- Public Transport
- Data Analytics
website: https://www.teralytics.net/
---
