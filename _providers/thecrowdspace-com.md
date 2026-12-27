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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/thecrowdspace-com/llms/thecrowdspace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecrowdspace-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thecrowdspace-com/well-known/thecrowdspace-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thecrowdspace-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thecrowdspace-com/hosts/thecrowdspace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecrowdspace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thecrowdspace-com/vendors/thecrowdspace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thecrowdspace-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://thecrowdspace.com/news/
- group: auth
  href: https://artifacts.apis.io/thecrowdspace-com/security/thecrowdspace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecrowdspace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thecrowdspace.com/
- group: company
  title: ''
  type: Blog
  url: https://thecrowdspace.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecrowdspace.com/privacy-policy/
coverage:
  checked: '2026-11-26'
  detail: No public developer program or API documentation found on thecrowdspace.com.
  evidence:
  - status: 200
    url: https://thecrowdspace.com/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: 'thecrowdspace-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://thecrowdspace.com/wp-content/uploads/2023/01/crowdspace-for-crowdfunding-platforms-640x436-1.png
layout: provider
modified: '2026-11-25'
name: CrowdSpace
nav: Providers
network: true
overview: 'CrowdSpace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  CrowdSpace''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CrowdSpace Domain Security
  slug: thecrowdspace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thecrowdspace-com
tags:
- Company
website: https://thecrowdspace.com/
---
