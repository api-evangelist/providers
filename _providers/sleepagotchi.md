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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/sleepagotchi/hosts/sleepagotchi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sleepagotchi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleepagotchi/vendors/sleepagotchi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sleepagotchi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sleepagotchi
- group: auth
  href: https://artifacts.apis.io/sleepagotchi/security/sleepagotchi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleepagotchi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sleepagotchi.com/
coverage:
  checked: '2026-12-21'
  detail: The provider's website offers no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://sleepagotchi.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Gotchi Labs builds a multi‑vertical consumer AI platform that powers specialized agents for health, fitness, commerce, productivity and everyday life. Its Sleepagotchi vertical combines AI‑driven sleep optimization, recovery tracking, activity monitoring and wearable data integration to create an AI‑powered wellness ecosystem. The platform integrates with Apple Watch, Fitbit, Oura, WHOOP and other devices, offering personalized sleep coaching and wellness insights to its growing user base.
layout: provider
modified: '2026-12-21'
name: Gotchi Labs
nav: Providers
network: true
overview: Gotchi Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer AI, Health and Wellness, Sleep Optimization, and AI Agents.
random_paper: 32
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 4.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gotchi Labs Domain Security
  slug: sleepagotchi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sleepagotchi
tags:
- Consumer AI
- Health and Wellness
- Sleep Optimization
- AI Agents
website: https://sleepagotchi.com/
---
