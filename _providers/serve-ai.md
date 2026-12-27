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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/serve-ai/hosts/serve-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serve-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/serve-ai/security/serve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serveaiglobal.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serveaiglobal.com/privacy-notice
created: '2026-12-23'
description: 'Serve AI (Serve) is a Y Combinator-backed company building "the People & AI Platform for Pest Control." It deploys AI inbound and outbound agents for pest control operators (PCOs): they answer customer calls at all hours, qualify leads, book inspection and service appointments directly onto the calendar, send confirmations, and re-engage prospects who reopen estimates. Serve says it is building the AI brain for large home-services operators. The company does not publish a public developer API, developer documentation or developer portal on its website.'
image: https://framerusercontent.com/images/37vVfLsPEeQWEOj7NNo16HRb76A.png
layout: provider
modified: '2026-12-23'
name: Serve AI
nav: Providers
network: true
overview: Serve AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Pest Control, and Home Services.
plans:
- name: Serve AI Plans Pricing
  plan_count: 0
  slug: serve-ai-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serve AI Domain Security
  slug: serve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serve-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Pest Control
- Home Services
- Field Service Management
- Voice AI
- Y Combinator
website: https://serveaiglobal.com/
---
