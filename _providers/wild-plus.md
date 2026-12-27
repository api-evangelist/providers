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
  href: https://artifacts.apis.io/wild-plus/hosts/wild-plus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wild-plus-hosts.yml
- group: other
  href: https://artifacts.apis.io/wild-plus/vendors/wild-plus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wild-plus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wild-plus/security/wild-plus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wild-plus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runalloy.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://bcv-prod.wild.plus/insight/alloy
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Alloy Automation (runalloy.com) is an embedded integration platform and unified API for SaaS product teams, listed in the Bain Capital Ventures portfolio as 'Alloy - an integration development platform for product teams'. This record is a harvest duplicate of the existing all/alloy-automation profile, which holds the company's API artifacts; it was created from the BCV portfolio page under a venue-derived slug.
layout: provider
modified: '2026-12-24'
name: Alloy Automation
nav: Providers
network: true
overview: Alloy Automation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration Platform, iPaaS, Unified API, and Embedded Integrations.
random_paper: 9
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alloy Automation Domain Security
  slug: wild-plus-domain-security
  summary_line: DMARC
slug: wild-plus
tags:
- Company
- Integration Platform
- iPaaS
- Unified API
- Embedded Integrations
- Duplicate
website: https://runalloy.com/
---
