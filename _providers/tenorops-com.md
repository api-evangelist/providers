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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TenorOps platform
  name: TenorOps API
  slug: tenorops-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tenorops-com/well-known/tenorops-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenorops-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenorops-com/hosts/tenorops-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenorops-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenorops-com/vendors/tenorops-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenorops-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tenorops.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TenorOps
- group: auth
  href: https://artifacts.apis.io/tenorops-com/security/tenorops-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenorops-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenorops.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tenorops.com/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://tenorops.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenorops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenorops.com/privacy
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at known endpoints on api.tenorops.com.
  evidence:
  - status: 404
    url: https://api.tenorops.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TenorOps provides an AI‑powered platform that streamlines restaurant operations by automating the first pass on task photos, delivery bills, and other operational data. The system offers real‑time oversight across locations, helping teams review, act, and follow up with contextual evidence. Features include daily standards enforcement, inventory tracking, production monitoring, and follow‑up workflows, all delivered through an intuitive dashboard and integrated free tools for cost calculations and checklists.
image: https://tenorops.com/og-home.png
layout: provider
modified: '2026-11-26'
name: TenorOps
nav: Providers
network: true
overview: 'TenorOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Restaurant, and Platform.


  TenorOps'' developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 15.6
  provenance:
    mcp: derived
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
- kind: domain-security
  name: TenorOps Domain Security
  slug: tenorops-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tenorops-com
tags:
- Company
- Artificial Intelligence
- Restaurant
- Platform
website: https://tenorops.com/
---
