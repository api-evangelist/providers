---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page for Jigsaw platform
  name: Jigsaw API
  slug: jigsaw
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/jigsawapps-com/plans/jigsawapps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jigsawapps-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jigsawapps-com/llms/jigsawapps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jigsawapps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jigsawapps-com/well-known/jigsawapps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jigsawapps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jigsawapps-com/hosts/jigsawapps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jigsawapps-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/jigsawapps-com/security/jigsawapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jigsawapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jigsawapps.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://jigsawapps.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jigsawapps.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jigsawapps.com/terms
coverage:
  checked: '2026-11-13'
  detail: API reference page returns 404 and no machine‑readable spec is available
  evidence:
  - status: 404
    url: https://jigsawapps.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Jigsaw is a group chat platform where each group operates as its own app. Users can type @jigsaw to request anything, and the chat updates once the group approves. It emphasizes self‑building chat experiences, offering a unique collaborative environment.
layout: provider
modified: '2026-11-12'
name: Jigsaw
nav: Providers
network: true
overview: 'Jigsaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Collaboration, Artificial Intelligence, Chatbots, and Productivity.


  Jigsaw''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Jigsaw Plans Pricing
  plan_count: 3
  slug: jigsawapps-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jigsawapps-com/jigsawapps-com-2026-12-08T221805.png
security:
- kind: domain-security
  name: Jigsaw Domain Security
  slug: jigsawapps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jigsawapps-com
tags:
- Messaging
- Collaboration
- Artificial Intelligence
- Chatbots
- Productivity
website: https://jigsawapps.com/
---
