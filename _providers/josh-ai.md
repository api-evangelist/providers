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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/josh-ai/vendors/josh-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/josh-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/josh-ai/well-known/josh-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/josh-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/josh-ai/hosts/josh-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/josh-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://josh.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.josh.ai/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://josh.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://josh.ai/press/
- group: other
  title: ''
  type: Leadership
  url: https://josh.ai/team
- group: auth
  href: https://artifacts.apis.io/josh-ai/security/josh-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/josh-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://josh.ai
coverage:
  checked: '2026-12-04'
  detail: Developer portal pages return HTML shells with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://josh.ai/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Josh.ai provides AI-driven voice control and automation for luxury smart homes. Their platform integrates with a wide range of devices, offering natural language interaction, personalized settings, and robust privacy protections. The company emphasizes over‑the‑air updates, advanced natural language processing, and a seamless iOS/Android app experience, positioning itself as a premium solution for high‑end residential automation.
image: https://d35408cyocioye.cloudfront.net/new2/josh_ai_fb.jpg
layout: provider
modified: '2026-12-04'
name: Josh.ai
nav: Providers
network: true
overview: 'Josh.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Artificial Intelligence, Voice Control, and Luxury.


  Josh.ai''s developer surface includes support and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/josh-ai/josh-ai-2026-12-08T222024.png
security:
- kind: domain-security
  name: Josh.ai Domain Security
  slug: josh-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: josh-ai
tags:
- Company
- Smart Home
- Artificial Intelligence
- Voice Control
- Luxury
website: https://josh.ai
---
