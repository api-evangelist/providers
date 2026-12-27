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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/theaslangroupllc-com/mcp/theaslangroupllc-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/theaslangroupllc-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/theaslangroupllc-com/hosts/theaslangroupllc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theaslangroupllc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theaslangroupllc-com/vendors/theaslangroupllc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theaslangroupllc-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theaslangroupllc.com/privacy
- group: auth
  href: https://artifacts.apis.io/theaslangroupllc-com/security/theaslangroupllc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theaslangroupllc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theaslangroupllc.com/
- group: other
  href: https://artifacts.apis.io/theaslangroupllc-com/privacy/theaslangroupllc-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theaslangroupllc-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://theaslangroupllc.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: The Aslan Group, operating as The Aslan LLC, provides AI‑powered intelligence platforms across financial, legal, health, and consumer decision‑making domains. Founded in 2001, it evolved from traditional financial consulting to a network of over 70 platforms delivering data‑driven insights via web and API interfaces for individuals, enterprises, and autonomous agents.
layout: provider
modified: '2026-10-29'
name: The Aslan Group
nav: Providers
network: true
overview: The Aslan Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Intelligence, Finance, and Platform.
random_paper: 4
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theaslangroupllc-com/theaslangroupllc-com-2026-11-03T144604.png
security:
- kind: domain-security
  name: The Aslan Group Domain Security
  slug: theaslangroupllc-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: theaslangroupllc-com
tags:
- Company
- Artificial Intelligence
- Intelligence
- Finance
- Platform
website: https://theaslangroupllc.com/
---
