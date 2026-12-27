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
- group: auth
  href: https://artifacts.apis.io/fabraix/security/fabraix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabraix-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://fabraix.com/blog
- group: company
  title: ''
  type: Website
  url: https://fabraix.com
- group: other
  title: ''
  type: X
  url: https://x.com/fabraixhq
- group: other
  title: ''
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/fabraix
created: '2026-07-17'
description: Fabraix builds red-teaming AI agents that continuously find security vulnerabilities in customer-facing AI systems. Its flagship product, Nyx, autonomously discovers exploits across chat, voice, browser, and coding agents without needing source-code access, drawing on a library of more than 10,000 jailbreaks and adaptive attack strategies that pursue promising approaches across hundreds of interactions. Fabraix also created ACE (Adversarial Cost to Exploit), a game-theoretic benchmark that measures AI security by the cost of a successful attack, enabling continuous, lower-cost vulnerability testing that re-assesses systems with each update. Fabraix is a Y Combinator (Summer 2026) company. This profile is maintained by the API Evangelist network; no public API, developer documentation, or machine-readable surface has been published by Fabraix at this time.
image: https://fabraix.com/og.png
layout: provider
modified: '2026-10-06'
name: Fabraix
nav: Providers
network: true
overview: 'Fabraix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, Red Teaming, AI Agents, and Adversarial Verification.


  Fabraix''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fabraix/fabraix-2026-07-25T214116.png
security:
- kind: domain-security
  name: Fabraix Domain Security
  slug: fabraix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabraix
tags:
- Company
- AI Security
- Red Teaming
- AI Agents
- Adversarial Verification
- Cybersecurity
- LLM Security
- Y Combinator
website: https://fabraix.com
---
