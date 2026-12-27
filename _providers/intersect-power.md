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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/intersect-power/hosts/intersect-power-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intersect-power-hosts.yml
- group: other
  href: https://artifacts.apis.io/intersect-power/vendors/intersect-power-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intersect-power-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.intersect.com/team/simon-ross
- group: auth
  href: https://artifacts.apis.io/intersect-power/security/intersect-power-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intersect-power-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intersect-power/security/intersect-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intersect-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intersect.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intersect.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.intersect.com/blog
- group: company
  title: ''
  type: News
  url: https://www.intersect.com/news
coverage:
  checked: '2026-12-05'
  detail: api.intersect.com returned no content for standard OpenAPI discovery paths and no docs host was found.
  evidence:
  - status: 0
    url: https://api.intersect.com/openapi.json
  - status: 0
    url: https://api.intersect.com/openapi.yaml
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Intersect Power is a clean‑energy and data‑center infrastructure company that builds large‑scale, fast‑ramping power projects to meet the growing energy demands of AI and hyperscale computing. The firm co‑locates industrial demand with renewable and firming energy sources, partnering with major technology and energy players to deliver reliable, low‑carbon power for data centers. Intersect was acquired by Google in 2026, expanding its capabilities in AI‑driven energy solutions.
image: https://intersect-power.transforms.svdcdn.com/production/pages/home/JRP_IP_07_1501-Edit.jpg?w=1200&h=630&q=82&auto=format%2Cavif&fit=crop&crop=focalpoint&fp-x=0.497&fp-y=0.5794&dm=1761679135&s=200ccc26eebebd21e48d1637391f415f
layout: provider
modified: '2026-12-04'
name: Intersect Power
nav: Providers
network: true
overview: 'Intersect Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Data Center, AI Infrastructure, and Renewable Power.


  Intersect Power''s developer surface includes engineering blog, product news, and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 13.2
      score: 15.3
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intersect-power/intersect-power-2026-12-08T220954.png
security:
- kind: domain-security
  name: Intersect Power Domain Security
  slug: intersect-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intersect Power Vulnerability Disclosure
  slug: intersect-power-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intersect-power
tags:
- Company
- Clean Energy
- Data Center
- AI Infrastructure
- Renewable Power
website: https://www.intersect.com
---
