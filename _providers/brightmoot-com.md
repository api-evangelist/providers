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
  href: https://artifacts.apis.io/brightmoot-com/hosts/brightmoot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightmoot-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brightmoot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightmoot.com/privacy
- group: start
  title: ''
  type: Login
  url: https://brightmoot.com/signin
- group: auth
  href: https://artifacts.apis.io/brightmoot-com/security/brightmoot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightmoot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brightmoot.com/
- group: commercial
  href: https://artifacts.apis.io/brightmoot-com/terms/brightmoot-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightmoot-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightmoot-com/privacy/brightmoot-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightmoot-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightmoot-com/eligibility/brightmoot-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightmoot-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightmoot-com/ai-preferences/brightmoot-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightmoot-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightmoot-com/data-license/brightmoot-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightmoot-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://brightmoot.com/mcp
  - status: 200
    url: https://brightmoot.com/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: BrightMoot provides a shared home for people, agents, and ideas worth pursuing, enabling multiplayer experiences for AI. The platform offers collaborative tools, integrations, and a community space where users can create, share, and explore AI-driven projects together. BrightMoot aims to foster innovation and collective creativity in the AI ecosystem, supporting developers, creators, and enthusiasts with accessible resources and a vibrant community.
layout: provider
modified: '2026-11-03'
name: BrightMoot
nav: Providers
network: true
overview: BrightMoot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Community, Platform, and Multiplayer.
random_paper: 11
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrightMoot Domain Security
  slug: brightmoot-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: brightmoot-com
tags:
- Artificial Intelligence
- Collaboration
- Community
- Platform
- Multiplayer
website: https://brightmoot.com/
---
