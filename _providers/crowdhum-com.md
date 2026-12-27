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
  href: https://artifacts.apis.io/crowdhum-com/hosts/crowdhum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crowdhum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crowdhum-com/vendors/crowdhum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crowdhum-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crowdhum.com/terms
- group: operate
  title: ''
  type: Support
  url: https://crowdhum.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crowdhum.com/privacy
- group: auth
  href: https://artifacts.apis.io/crowdhum-com/security/crowdhum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdhum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crowdhum.com/
coverage:
  checked: '2026-11-04'
  detail: CrowdHum provides a polling platform but offers no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://crowdhum.com/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: CrowdHum provides a live audience polling platform that enables facilitators to quickly set up interactive polls using QR codes. Participants vote via their phones, with results displayed in real-time visualizations. The service requires no app installation, offers AI‑drafted questions, and delivers polished recap reports after each session. It targets meetings, workshops, conferences, and classrooms, emphasizing ease of use, instant setup, and engaging visual feedback.
layout: provider
modified: '2026-11-04'
name: CrowdHum
nav: Providers
network: true
overview: 'CrowdHum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Audience Polling, Live Polling, QR Codes, Artificial Intelligence, and Facilitator Tools.


  CrowdHum''s developer surface includes support and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CrowdHum Domain Security
  slug: crowdhum-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crowdhum-com
tags:
- Audience Polling
- Live Polling
- QR Codes
- Artificial Intelligence
- Facilitator Tools
website: https://crowdhum.com/
---
