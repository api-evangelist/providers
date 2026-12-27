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
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lity-club/llms/lity-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lity-club-llms.txt
- group: other
  href: https://artifacts.apis.io/lity-club/a2a/lity-club-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lity-club-a2a.yml
- group: other
  href: https://artifacts.apis.io/lity-club/hosts/lity-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lity-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/lity-club/vendors/lity-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lity-club-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lity.club/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lity.club/privacy.html
- group: auth
  href: https://artifacts.apis.io/lity-club/security/lity-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lity-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lity.club/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.lity.club/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lity Club is an AI‑powered legal copilot platform that provides free instant analysis of legal situations and connects users with verified lawyers across EU and USA jurisdictions. It aims to make quality legal guidance accessible, transparent, and efficient for individuals and law firms, leveraging AI to handle routine tasks while lawyers focus on strategy.
image: https://www.lity.club/og-image.png
layout: provider
modified: '2026-11-17'
name: Lity Club
nav: Providers
network: true
overview: Lity Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Platform, EU, and USA.
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.03
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lity-club/lity-club-2026-12-08T224943.png
security:
- kind: domain-security
  name: Lity Club Domain Security
  slug: lity-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lity-club
tags:
- Legal Tech
- Artificial Intelligence
- Platform
- EU
- USA
website: https://lity.club/
---
