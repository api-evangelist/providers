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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/luumlash/hosts/luumlash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luumlash-hosts.yml
- group: other
  href: https://artifacts.apis.io/luumlash/vendors/luumlash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luumlash-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luumlash.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.luumlash.com/blog
- group: auth
  href: https://artifacts.apis.io/luumlash/security/luumlash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luumlash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/luumlash/security/luumlash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luumlash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luumlash.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.luumlash.com/
  - status: 200
    url: https://www.hiive.com/securities/luumlash-stock
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Luumlash provides robotic lash extension services, offering a natural full set for $199 and refills for $99, with an optional volume boost for $40. The process combines a robot that applies lashes with feather‑light flexible wands and a human lash artist who finalizes the results. Services are aimed at clients seeking faster, safer, and more comfortable lash applications.
image: http://static1.squarespace.com/static/618f6081ed9ed50731b41cf3/t/6a6a449992fab60b9a678b8c/1760024646668/Untitled+design2.png?format=1500w
layout: provider
modified: '2026-12-15'
name: Luumlash
nav: Providers
network: true
overview: 'Luumlash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Luumlash''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Luumlash Domain Security
  slug: luumlash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Luumlash Vulnerability Disclosure
  slug: luumlash-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: luumlash
tags:
- Company
website: https://www.luumlash.com/
---
