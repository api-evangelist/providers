---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/residua-ai/hosts/residua-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/residua-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/residua-ai/vendors/residua-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/residua-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/residua-ai/security/residua-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/residua-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://residua.ai/
coverage:
  checked: '2026-12-23'
  detail: residua.ai is a pre-launch waitlist page whose About page describes end-user cognition tools; api., docs., developers. and app.residua.ai all return 404 and no spec, SDK or docs are published.
  evidence:
  - status: 200
    url: https://residua.ai/about
  - status: 404
    url: https://api.residua.ai/
  - status: 404
    url: https://docs.residua.ai/
  - status: 404
    url: https://residua.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Residua AI is a Brooklyn, NY software company, backed by Union Square Ventures, building tools for human cognition: a small team of machine learning researchers and interface designers developing products that help people sift through the noise of their daily digital experience and turn personal data into networks of knowledge and meaning. Its site currently offers only a waitlist signup and publishes no API, SDK, developer documentation or pricing.'
image: https://residua.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Residua AI
nav: Providers
network: true
overview: Residua AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Knowledge Management, and Personal Data.
random_paper: 36
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Residua AI Domain Security
  slug: residua-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: residua-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Knowledge Management
- Personal Data
- Productivity
website: https://residua.ai/
---
