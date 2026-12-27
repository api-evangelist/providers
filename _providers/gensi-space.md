---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gensi-space/plans/gensi-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gensi-space-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gensi-space/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gensi-space/llms/gensi-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gensi-space-llms.txt
- group: other
  href: https://artifacts.apis.io/gensi-space/a2a/gensi-space-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gensi-space-a2a.yml
- group: other
  href: https://artifacts.apis.io/gensi-space/hosts/gensi-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gensi-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/gensi-space/vendors/gensi-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gensi-space-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gensi.space/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://gensi.space/pricing/
- group: auth
  href: https://artifacts.apis.io/gensi-space/security/gensi-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gensi-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gensi.space/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://gensi.space/mcp
  - status: null
    url: https://bc.gensi.space/mcp
  - status: 200
    url: https://gensi.space/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Gensi Space provides a free‑forever Telegram group administration toolkit that includes moderation features, engagement games, and a red‑packet wallet. The service is aimed at Telegram group owners and admins who need moderation, activity, and point‑based reward tools without paying a subscription.
layout: provider
modified: '2026-11-09'
name: gensi-space
nav: Providers
network: true
overview: 'gensi-space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Engagement Games, Red Packets, and Moderation.


  gensi-space''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: gensi-space Plans Pricing
  plan_count: 4
  slug: gensi-space-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: gensi-space Domain Security
  slug: gensi-space-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gensi-space
tags:
- Engagement Games
- Red Packets
- Moderation
website: https://gensi.space/
---
