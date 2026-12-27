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
  href: https://artifacts.apis.io/the33rdteam/hosts/the33rdteam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the33rdteam-hosts.yml
- group: other
  href: https://artifacts.apis.io/the33rdteam/vendors/the33rdteam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the33rdteam-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.the33rdteam.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.the33rdteam.com/privacy-policy-2/
- group: start
  title: ''
  type: Login
  url: https://www.the33rdteam.com/login/
- group: auth
  href: https://artifacts.apis.io/the33rdteam/security/the33rdteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the33rdteam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.the33rdteam.com
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine-readable contract was found on the provider's website.
  evidence:
  - status: 404
    url: https://www.the33rdteam.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: The 33rd Team provides in‑depth analysis, expert insights, and data‑driven content for NFL fans and professionals. Combining decades of on‑field experience with cutting‑edge technology, they deliver advanced analytics products, consulting services, and a media network that covers game previews, player breakdowns, and behind‑the‑scenes stories. Their mission is to bring fans closer to the game through innovative data collection and reporting solutions.
image: https://www.the33rdteam.com/wp-content/uploads/2025/09/Zenith-Data-Dashboard@2x-1.png
layout: provider
modified: '2026-12-23'
name: The 33rd Team
nav: Providers
network: true
overview: The 33rd Team is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Analytics, Media, and Consulting.
random_paper: 20
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The 33rd Team Domain Security
  slug: the33rdteam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the33rdteam
tags:
- Company
- Sports
- Analytics
- Media
- Consulting
website: https://www.the33rdteam.com
---
