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
  href: https://artifacts.apis.io/shotspotter-com/hosts/shotspotter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shotspotter-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.soundthinking.com/contact/support-and-training/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shotspotter.com/login?redirect=/
- group: auth
  title: ''
  type: Security
  url: https://www.soundthinking.com/security/safepointe
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soundthinking.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cms.soundthinking.com/api/media/file/SoundThinking-Launch-External-QA-FINAL.pdf?v=2026-06-28T14%3A19%3A03.064Z
- group: company
  title: ''
  type: Blog
  url: https://www.soundthinking.com/blog
- group: auth
  href: https://artifacts.apis.io/shotspotter-com/security/shotspotter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotspotter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotspotter.com
- group: other
  href: https://artifacts.apis.io/shotspotter-com/privacy/shotspotter-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shotspotter-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://shotspotter.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Shotspotter provides AI‑driven public safety solutions that combine acoustic detection technology with strategic advisory services to help cities and agencies detect, locate, and respond to gunfire incidents in real time. Their platform delivers operational intelligence, situational awareness, and actionable insights to improve investigations and protect communities.
image: https://cms.soundthinking.com/api/media/file/st-open-graph-homepage-1200x630.webp?v=2026-07-18T14%3A14%3A45.922Z
layout: provider
modified: '2026-10-22'
name: Shotspotter
nav: Providers
network: true
overview: 'Shotspotter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Artificial Intelligence, Acoustic Detection, and Real-time Alerts.


  Shotspotter''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shotspotter-com/shotspotter-com-2026-11-03T143155.png
security:
- kind: domain-security
  name: Shotspotter Domain Security
  slug: shotspotter-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shotspotter-com
tags:
- Company
- Public Safety
- Artificial Intelligence
- Acoustic Detection
- Real-time Alerts
- Community Safety
website: https://shotspotter.com
---
