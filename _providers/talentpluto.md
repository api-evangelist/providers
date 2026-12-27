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
- group: auth
  href: https://artifacts.apis.io/talentpluto/security/talentpluto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talentpluto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talentpluto.com
created: '2026-07-17'
description: Talentpluto (Pluto) is an AI voice-agent platform for professional discovery and recruitment, founded in 2025 and part of Y Combinator's Summer 2026 batch out of New York City. Professionals talk to Pluto for about ten minutes about what they have done, what they are great at, and what they want next; Pluto turns that private conversation into a discoverable professional profile that the person controls and that can be shared with people and AI agents. For hiring, companies describe what they need and Pluto searches its network and the broader market, evaluates fit on both sides, privately confirms interest, and facilitates warm introductions when there is mutual alignment. The company positions Pluto as a source of truth for career context in an internet increasingly built for agents. As of profiling it is a consumer- and recruiter-facing product with no public developer API, SDK, documentation portal, or other machine-facing surface; this profile is a network stub awaiting
  a real API surface to enrich.
image: https://talentpluto.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Talentpluto
nav: Providers
network: true
overview: Talentpluto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent, and Careers.
random_paper: 12
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 17.9
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.47
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/talentpluto/talentpluto-2026-09-02T162452.png
security:
- kind: domain-security
  name: Talentpluto Domain Security
  slug: talentpluto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talentpluto
tags:
- Company
- Recruiting
- Hiring
- Talent
- Careers
- AI Agents
- Voice AI
- Job
- Y Combinator
website: https://talentpluto.com
---
