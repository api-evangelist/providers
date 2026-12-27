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
- group: agent
  href: https://artifacts.apis.io/oeconnection/llms/oeconnection-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oeconnection-llms.txt
- group: other
  href: https://artifacts.apis.io/oeconnection/hosts/oeconnection-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oeconnection-hosts.yml
- group: other
  href: https://artifacts.apis.io/oeconnection/vendors/oeconnection-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oeconnection-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://oeconnection.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oeconnection.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://oeconnection.com/login/
- group: company
  title: ''
  type: Blog
  url: https://oeconnection.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oeconnection
- group: auth
  href: https://artifacts.apis.io/oeconnection/security/oeconnection-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oeconnection-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oeconnection.com/
coverage:
  checked: '2026-11-16'
  detail: Provider documentation portal renders pages via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://portal.oeconnection.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: OEConnection provides automotive software solutions that simplify parts ordering, inventory management, and dealership optimization. Their platform offers real-time pricing and availability for OEM collision parts, mechanical parts, and aftermarket components, enabling dealers and repair shops to streamline procurement and improve revenue. The company also delivers tools for insurance solutions, performance coaching, and digital marketing, targeting the automotive repair ecosystem.
image: https://imagedelivery.net/qepVjRtViNyWUXWqc-2mUg/2841ee7f52a76771/og
layout: provider
modified: '2026-11-16'
name: OEConnection
nav: Providers
network: true
overview: 'OEConnection is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Software, Parts Management, Dealership, and Insurance.


  OEConnection''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OEConnection Domain Security
  slug: oeconnection-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oeconnection
tags:
- Automotive
- Software
- Parts Management
- Dealership
- Insurance
website: https://oeconnection.com/
---
