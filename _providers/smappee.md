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
  href: https://artifacts.apis.io/smappee/vendors/smappee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smappee-vendors.yml
- group: other
  href: https://artifacts.apis.io/smappee/hosts/smappee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smappee-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.smappee.com/hc/en-gb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smappee.com/eu/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smappee
- group: auth
  href: https://artifacts.apis.io/smappee/security/smappee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smappee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smappee.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.smappee.com/mcp
  - status: 200
    url: https://smappee.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Smappee provides an energy intelligence platform that connects, visualises, predicts and manages energy flows across residential, commercial and industrial sites. Their solutions include energy management software, smart charging for electric vehicles, storage integration and analytics to optimise renewable energy use, reduce costs and increase self‑consumption. The company serves utilities, businesses, real‑estate owners and transport operators, offering a cloud‑based dashboard and APIs for real‑time data access and control.
image: https://www.smappee.com/uploads/Logos/Smappee/_1200x630_crop_center-center_82_none/smappee-social-share.jpg?mtime=1753357816
layout: provider
modified: '2026-11-16'
name: Smappee
nav: Providers
network: true
overview: 'Smappee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, IoT, Smart Grid, Software-as-a-Service, and Company.


  Smappee''s developer surface includes support and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smappee Domain Security
  slug: smappee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smappee
tags:
- Energy
- IoT
- Smart Grid
- Software-as-a-Service
- Company
website: https://smappee.com/
---
