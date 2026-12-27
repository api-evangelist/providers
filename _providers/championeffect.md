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
  href: https://artifacts.apis.io/championeffect/hosts/championeffect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/championeffect-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.championeffect.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.championeffect.com/privacy
- group: start
  title: ''
  type: Login
  url: https://championeffect.com/login
- group: auth
  href: https://artifacts.apis.io/championeffect/security/championeffect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/championeffect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://championeffect.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://championeffect.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: ChampionEffect teaches AI fluency by improving the real work your team does today. Their AI coach assists sales reps, support agents, product managers, engineers, marketers, and recruiters, offering workflow suggestions, tool recommendations, and creative AI use cases tailored to each role. The platform aims to embed AI into everyday business processes, enhancing productivity and decision‑making across the organization.
image: https://championeffect.com/og-card.png
layout: provider
modified: '2026-12-13'
name: ChampionEffect
nav: Providers
network: true
overview: ChampionEffect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Coaching, Productivity, and Enterprise.
random_paper: 28
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ChampionEffect Domain Security
  slug: championeffect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: championeffect
tags:
- Company
- Artificial Intelligence
- Coaching
- Productivity
- Enterprise
website: https://championeffect.com
---
