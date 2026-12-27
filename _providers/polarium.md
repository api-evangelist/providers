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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Polarium provides a developer portal at https://portal.polarium.com/ but no public machine-readable API contract was found.
  name: Polarium API
  slug: polarium-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/polarium/vendors/polarium-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polarium-vendors.yml
- group: agent
  href: https://artifacts.apis.io/polarium/llms/polarium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polarium-llms.txt
- group: agent
  href: https://artifacts.apis.io/polarium/well-known/polarium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polarium-well-known.yml
- group: other
  href: https://artifacts.apis.io/polarium/hosts/polarium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polarium-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polarium.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://polarium.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.polarium.com/
- group: auth
  href: https://artifacts.apis.io/polarium/security/polarium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polarium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polarium.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 301
    url: https://portal.polarium.com/s/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: 'Polarium is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://images.ohmyhosting.se/KVWBStoVqFRytVkvCO7nFSNtB9Y=/1200x630/smart/filters:format(jpeg):quality(85):fill(white,1)/https%3A%2F%2Fpolarium.com%2Fwp-content%2Fuploads%2F2022%2F11%2FPolarium_Cabinet_WEBB-10.png
layout: provider
modified: '2026-12-17'
name: Polarium
nav: Providers
network: true
overview: Polarium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 33
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 9.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polarium Domain Security
  slug: polarium-domain-security
  summary_line: DMARC
slug: polarium
tags:
- Company
website: https://polarium.com
---
