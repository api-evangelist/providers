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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/clush/llms/clush-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clush-llms.txt
- group: other
  href: https://artifacts.apis.io/clush/hosts/clush-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clush-hosts.yml
- group: other
  href: https://artifacts.apis.io/clush/vendors/clush-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clush-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clush.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clush.ai/privacy01
- group: company
  title: ''
  type: Newsroom
  url: https://www.clush.ai/news
- group: company
  title: ''
  type: Blog
  url: https://www.clush.ai/blog
- group: auth
  href: https://artifacts.apis.io/clush/security/clush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clush-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clush.ai
- group: other
  href: https://artifacts.apis.io/clush/privacy/clush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clush-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.clush.ai/mcp
  - status: 200
    url: https://www.clush.ai
  - status: 403
    url: https://equityzen.com/company/clush
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Clush is a Korean‑based AI and cloud services company offering a suite of platforms such as AXLEON for data, MLOps, and cloud-native infrastructure, alongside enterprise collaboration tools, security consulting, and GPU‑as‑a‑Service. The firm focuses on AI transformation, cloud-native application development, and secure, scalable infrastructure for enterprises.
layout: provider
modified: '2026-10-09'
name: Clush
nav: Providers
network: true
overview: 'Clush is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cloud, Platform, and South Korea.


  Clush''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clush/clush-2026-11-03T124623.png
security:
- kind: domain-security
  name: Clush Domain Security
  slug: clush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clush
tags:
- Company
- Artificial Intelligence
- Cloud
- Platform
- South Korea
website: https://www.clush.ai
---
