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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/onecrew/llms/onecrew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onecrew-llms.txt
- group: agent
  href: https://artifacts.apis.io/onecrew/well-known/onecrew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onecrew-well-known.yml
- group: other
  href: https://artifacts.apis.io/onecrew/hosts/onecrew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onecrew-hosts.yml
- group: other
  href: https://artifacts.apis.io/onecrew/vendors/onecrew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onecrew-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getonecrew.com/
- group: operate
  title: ''
  type: Support
  url: https://support.getonecrew.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getonecrew.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.getonecrew.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.getonecrew.com/blog
- group: auth
  href: https://artifacts.apis.io/onecrew/security/onecrew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onecrew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getonecrew.com
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch OpenAPI at https://api.getonecrew.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.getonecrew.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: OneCrew provides an all‑in‑one software platform for asphalt paving crews, offering tools for estimating, scheduling, invoicing, and communication. The solution streamlines operations, improves crew coordination, and helps contractors increase productivity and profitability through a cloud‑based interface.
image: https://cdn.prod.website-files.com/67c7736ad8fb3b2f04a09e15/6b0ff8da1e75f49f19adc8d2_open-graph-image.png
layout: provider
modified: '2026-12-17'
name: OneCrew
nav: Providers
network: true
overview: 'OneCrew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Asphalt, Paving, Construction, and Software-as-a-Service.


  OneCrew''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneCrew Domain Security
  slug: onecrew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onecrew
tags:
- Company
- Asphalt
- Paving
- Construction
- Software-as-a-Service
website: https://getonecrew.com
---
