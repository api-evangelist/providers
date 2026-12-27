---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only connection between your F1Laps account and a compatible AI assistant.
  name: F1Laps MCP
  slug: f1laps-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/f1laps-com/plans/f1laps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/f1laps-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/f1laps-com/llms/f1laps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/f1laps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/f1laps-com/well-known/f1laps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/f1laps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/f1laps-com/hosts/f1laps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/f1laps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/f1laps-com/vendors/f1laps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/f1laps-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.f1laps.com/profile/login/
- group: company
  title: ''
  type: Blog
  url: https://www.f1laps.com/blog/
- group: auth
  href: https://artifacts.apis.io/f1laps-com/security/f1laps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f1laps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://f1laps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.f1laps.com/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.f1laps.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.f1laps.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.f1laps.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.f1laps.com/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.f1laps.com/faqs/what-is-f1laps/
- group: commercial
  href: https://artifacts.apis.io/f1laps-com/terms/f1laps-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/f1laps-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/f1laps-com/privacy/f1laps-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/f1laps-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://f1laps.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.f1laps.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: The only API endpoint documented is the MCP at https://www.f1laps.com/mcp, which returns 401 Unauthorized without authentication.
  evidence:
  - status: 401
    url: https://www.f1laps.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: F1Laps is your F1 game hub to improve your race results and lap times, monitor your car telemetry, and compare yourself against the community. It offers AI difficulty recommendations, telemetry analysis, community-shared car setups, and global leaderboards. Users can track practice, qualifying, sprint, and race data automatically, analyze sector performance, tyre degradation, and ERS deployment, and access personalized insights to become better F1 game racers. The platform supports Career Mode, MyTeam, and Championship experiences, providing tools for setup sharing and performance tracking.
image: https://www.f1laps.com/static/icons/favicon/app-icon-large.png
layout: provider
modified: '2026-11-07'
name: F1Laps
nav: Providers
network: true
overview: 'F1Laps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include F1, Gaming, Telemetry, Esports, and Artificial Intelligence.


  F1Laps'' developer surface includes engineering blog, documentation, pricing, support, getting-started guide, and 14 more developer resources.'
plans:
- name: F1Laps Plans Pricing
  plan_count: 3
  slug: f1laps-com-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: F1Laps Authentication
  slug: f1laps-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: F1Laps Domain Security
  slug: f1laps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: f1laps-com
tags:
- F1
- Gaming
- Telemetry
- Esports
- Artificial Intelligence
website: https://f1laps.com/
---
