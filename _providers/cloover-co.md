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
  href: https://artifacts.apis.io/cloover-co/llms/cloover-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloover-co-llms.txt
- group: other
  href: https://artifacts.apis.io/cloover-co/hosts/cloover-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloover-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloover-co/vendors/cloover-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloover-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.cloover.co/
- group: auth
  href: https://artifacts.apis.io/cloover-co/security/cloover-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloover-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloover.co
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://cloover.co
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: 'Cloover Co is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: https://0aeac0450c2e8474c1b4d8b795d70af4.cdn.bubble.io/cdn-cgi/image/f=auto,fit=contain,dpr=1/f1698050729390x492182688920886000/Favicon-64x64.png
layout: provider
modified: '2026-12-13'
name: Cloover Co
nav: Providers
network: true
overview: 'Cloover Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Cloover Co''s developer surface includes support and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 4.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cloover Co Domain Security
  slug: cloover-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloover-co
tags:
- Company
website: https://cloover.co
---
