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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mozonic provides an AI‑native digital audio workstation and mix analysis platform with a developer API referenced at the API documentation page.
  name: Mozonic API
  slug: mozonic-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mozonic-com/plans/mozonic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mozonic-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mozonic-com/llms/mozonic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mozonic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mozonic-com/well-known/mozonic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mozonic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mozonic-com/hosts/mozonic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mozonic-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://mozonic.com/security
- group: start
  title: ''
  type: Login
  url: https://app.mozonic.com/auth/login
- group: auth
  href: https://artifacts.apis.io/mozonic-com/security/mozonic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mozonic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mozonic-com/security/mozonic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozonic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mozonic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mozonic.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mozonic.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://mozonic.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mozonic.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://mozonic.com/roadmap
- group: operate
  title: ''
  type: Support
  url: https://mozonic.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mozonic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mozonic.com/privacy
coverage:
  checked: '2026-11-18'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found after exhaustive probing.
  evidence:
  - status: 200
    url: https://mozonic.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mozonic provides an AI‑native digital audio workstation (DAW) and mix analysis platform. It offers a free tier for basic mix scoring and a paid subscription for stem analysis, mastering, DSP auto‑fix, and AI‑driven assistance. Users can upload audio files, receive objective metrics, and get automated corrections, with integrations for Ableton Live via the Mozonic Agent. The service targets independent producers, engineers, and creators seeking faster, data‑driven mixing workflows.
image: https://mozonic.com/opengraph-image
layout: provider
modified: '2026-11-18'
name: Mozonic
nav: Providers
network: true
overview: 'Mozonic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Artificial Intelligence, Music Production, Digital Audio Workstation, and Mix Analysis.


  Mozonic''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Mozonic Plans Pricing
  plan_count: 3
  slug: mozonic-com-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mozonic Domain Security
  slug: mozonic-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mozonic Vulnerability Disclosure
  slug: mozonic-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: mozonic-com
tags:
- Audio
- Artificial Intelligence
- Music Production
- Digital Audio Workstation
- Mix Analysis
website: https://mozonic.com/
---
