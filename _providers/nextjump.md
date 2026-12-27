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
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nextjump/llms/nextjump-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextjump-llms.txt
- group: agent
  href: https://artifacts.apis.io/nextjump/well-known/nextjump-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextjump-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextjump/hosts/nextjump-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextjump-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextjump/vendors/nextjump-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextjump-vendors.yml
- group: build
  href: https://artifacts.apis.io/nextjump/packages/nextjump-packages.yml
  title: ''
  type: SDKs
  url: packages/nextjump-packages.yml
- group: build
  href: https://artifacts.apis.io/nextjump/packages/nextjump-packages.yml
  title: ''
  type: Packages
  url: packages/nextjump-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NextJump
- group: auth
  href: https://artifacts.apis.io/nextjump/security/nextjump-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextjump-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextjump.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nextjump.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: NextJump provides a global employee perks and leadership development platform, offering discount programs, coaching, and AI‑driven learning experiences to improve decision‑making and performance across organizations. The company combines a perks marketplace with the AiCoach platform, delivering curated benefits, training modules, and community events for employees worldwide.
image: https://static.wixstatic.com/media/faa6cb_efe1021e98954801b4d4d03c6701ea9d%7Emv2.png/v1/fit/w_2500,h_1330,al_c/faa6cb_efe1021e98954801b4d4d03c6701ea9d%7Emv2.png
layout: provider
modified: '2026-12-17'
name: NextJump
nav: Providers
network: true
overview: NextJump is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Leadership Development, AI Coaching, and Perks Marketplace.
random_paper: 11
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 8.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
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
security:
- kind: domain-security
  name: NextJump Domain Security
  slug: nextjump-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextjump
tags:
- Company
- Employee Benefits
- Leadership Development
- AI Coaching
- Perks Marketplace
website: https://www.nextjump.com/
---
