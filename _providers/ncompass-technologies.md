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
- group: auth
  href: https://artifacts.apis.io/ncompass-technologies/well-known/ncompass-technologies-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ncompass-technologies-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/ncompass-technologies/well-known/ncompass-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ncompass-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/ncompass-technologies/hosts/ncompass-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ncompass-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/ncompass-technologies/vendors/ncompass-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ncompass-technologies-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ncompass.tech/
- group: auth
  href: https://artifacts.apis.io/ncompass-technologies/security/ncompass-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncompass-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncompass.tech
- group: company
  title: ''
  type: Blog
  url: https://blog.ncompass.tech
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.ncompass.tech
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: nCompass Technologies provides performance engineering solutions for AI platform teams, focusing on identifying and fixing CPU‑GPU bottlenecks in large language model deployments. Their agents monitor, profile, and optimize inference stacks, helping customers achieve lower latency and higher throughput while reducing infrastructure costs. The company emphasizes open‑source community collaboration and offers consulting to tailor performance improvements for custom AI workloads.
image: https://www.ncompass.tech/og-image.png
layout: provider
modified: '2026-12-23'
name: nCompass Technologies
nav: Providers
network: true
overview: 'nCompass Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Performance, Optimization, and Monitoring.


  nCompass Technologies'' developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 9.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nCompass Technologies Domain Security
  slug: ncompass-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ncompass-technologies
tags:
- Company
- Artificial Intelligence
- Performance
- Optimization
- Monitoring
website: https://www.ncompass.tech
---
