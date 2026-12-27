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
  href: https://artifacts.apis.io/tulotero-com/hosts/tulotero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tulotero-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TuLotero
- group: auth
  href: https://artifacts.apis.io/tulotero-com/security/tulotero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tulotero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tulotero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tulotero.com/about/
- group: operate
  title: ''
  type: Support
  url: https://tulotero.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://tulotero.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tulotero.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tulotero.com/privacy-policy/
coverage:
  checked: '2026-11-27'
  detail: The provider's website offers human‑readable documentation but no published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec.
  evidence:
  - status: 200
    url: https://tulotero.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: TuLotero USA Corp. operates a mobile lottery platform offering users the ability to play state lottery games such as Powerball, Mega Millions, and regional draws across multiple U.S. states. The service emphasizes fee‑free participation, secure banking integrations, and compliance with data‑protection regulations. It provides a web app and native iOS/Android applications, with features like instant ticket purchase, result notifications, and responsible‑gaming tools.
image: https://tulotero.com/images/favicons/card.png
layout: provider
modified: '2026-11-27'
name: TuLotero
nav: Providers
network: true
overview: 'TuLotero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lottery, Subscription, and Powerball.


  TuLotero''s developer surface includes documentation, support, engineering blog, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: TuLotero Domain Security
  slug: tulotero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tulotero-com
tags:
- Lottery
- Subscription
- Powerball
website: https://tulotero.com/
---
