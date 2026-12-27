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
  href: https://artifacts.apis.io/knowledgework/hosts/knowledgework-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowledgework-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://knowledgework.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowledgework.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/knowledgework/security/knowledgework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowledgework-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowledgework.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://knowledgework.com/mcp
  - status: 200
    url: https://knowledgework.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Knowledgework (株式会社ナレッジワーク) is a Japanese company focused on enabling societal joy through technology. Their mission is to contribute to a society where opportunities to deliver “the joy of being able to do” arise daily. The company offers AI‑enabled platforms and services that integrate human intelligence with work, aiming to create a more fulfilling daily experience for people.
image: https://storage.googleapis.com/production-os-assets/assets/40f6f9bb-c587-48ef-bf4d-76a86f2ccc79
layout: provider
modified: '2026-12-05'
name: Knowledgework
nav: Providers
network: true
overview: Knowledgework is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Japan, and Technology.
random_paper: 11
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 7.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowledgework/knowledgework-2026-12-08T223144.png
security:
- kind: domain-security
  name: Knowledgework Domain Security
  slug: knowledgework-domain-security
  summary_line: TLSv1.3 · DMARC
slug: knowledgework
tags:
- Company
- Artificial Intelligence
- Platform
- Japan
- Technology
website: https://knowledgework.com
---
