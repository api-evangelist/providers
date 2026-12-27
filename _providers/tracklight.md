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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tracklight/llms/tracklight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracklight-llms.txt
- group: agent
  href: https://artifacts.apis.io/tracklight/well-known/tracklight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracklight-well-known.yml
- group: other
  href: https://artifacts.apis.io/tracklight/hosts/tracklight-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tracklight-hosts.yml
- group: other
  href: https://artifacts.apis.io/tracklight/vendors/tracklight-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tracklight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tracklight.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tracklight.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tracklight.ai/news
- group: company
  title: ''
  type: Blog
  url: https://www.tracklight.ai/blog
- group: auth
  href: https://artifacts.apis.io/tracklight/security/tracklight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracklight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tracklight.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.tracklight.ai/mcp
  - status: 200
    url: https://www.tracklight.ai
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: TrackLight provides an AI‑powered fraud detection platform for government and healthcare programs. Leveraging billions of data points, it uncovers fraudulent actors, maps schemes, and delivers risk scores, alerts, and investigation‑ready intelligence. Built by former federal and state investigators with over 200 years of combined experience, the service offers explainable AI, rapid deployment, and cloud‑based integration to help agencies stop billions in fraud losses.
layout: provider
modified: '2026-12-23'
name: TrackLight
nav: Providers
network: true
overview: 'TrackLight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fraud Prevention, Government, and Healthcare.


  TrackLight''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrackLight Domain Security
  slug: tracklight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tracklight
tags:
- Company
- Artificial Intelligence
- Fraud Prevention
- Government
- Healthcare
website: https://www.tracklight.ai
---
