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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Apixio, part of Datavant.
  name: Apixio API
  slug: apixio-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datavant.com/feed
- group: auth
  href: https://artifacts.apis.io/apixio/well-known/apixio-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apixio-status-security.txt
- group: agent
  href: https://artifacts.apis.io/apixio/well-known/apixio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apixio-well-known.yml
- group: other
  href: https://artifacts.apis.io/apixio/hosts/apixio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apixio-hosts.yml
- group: other
  href: https://artifacts.apis.io/apixio/vendors/apixio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apixio-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datavant.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datavant.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.datavant.com/about/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.datavant.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datavant
- group: auth
  href: https://artifacts.apis.io/apixio/security/apixio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apixio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datavant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apixio.relayto.com
- group: docs
  title: ''
  type: APIReference
  url: https://review.apixio.com
- group: start
  title: ''
  type: GettingStarted
  url: https://review.apixio.com/login
coverage:
  checked: 2026-09-25
  detail: Review site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://review.apixio.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Apixio provides AI-powered healthcare data solutions, improving operations, payments, and clinical outcomes for health plans and providers. The company, now part of Datavant, offers a Connected Care Platform that leverages actionable AI technology and flexible services to enable accurate payments, high‑quality patient care, and value‑based reimbursement models.
image: https://www.datavant.com/opengraph.png
layout: provider
modified: '2026-10-06'
name: Apixio
nav: Providers
network: true
overview: 'Apixio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Apixio''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 28.6
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apixio/apixio-2026-10-11T095933.png
security:
- kind: domain-security
  name: Apixio Domain Security
  slug: apixio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: apixio
tags:
- Company
website: https://datavant.com/
---
