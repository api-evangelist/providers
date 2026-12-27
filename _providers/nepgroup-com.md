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
  href: https://artifacts.apis.io/nepgroup-com/hosts/nepgroup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nepgroup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nepgroup-com/vendors/nepgroup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nepgroup-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nepgroup.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.nepgroup.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nepgroup.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nepgroup.com/newsroom
- group: auth
  href: https://artifacts.apis.io/nepgroup-com/security/nepgroup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nepgroup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nepgroup.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.nepgroup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: NEP Group is a global media services company providing end‑to‑end production, broadcast, and content solutions. It operates a network of OB trucks, fly‑packs, studios, and cloud‑based platforms, delivering live coverage, post‑production, graphics, talent logistics, and distribution services for sports, entertainment, and corporate events worldwide.
image: https://cdn.prod.website-files.com/685ec3fa6b1973f9f4e0f9c5/6876c0dc0ba580158297b183_67e401acab5b6d6fa0762718_NEP_Custom_Flypack_Solutions__ca8b55.jpg
layout: provider
modified: '2026-12-14'
name: NEP Group
nav: Providers
network: true
overview: 'NEP Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Broadcast, Production, Technology, and Services.


  NEP Group''s developer surface includes support and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NEP Group Domain Security
  slug: nepgroup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nepgroup-com
tags:
- Media
- Broadcast
- Production
- Technology
- Services
- Company
website: https://nepgroup.com
---
