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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Kognic's annotation platform
  name: Kognic API
  slug: kognic-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/kognic/changelog/kognic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kognic-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kognic/llms/kognic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kognic-llms.txt
- group: agent
  href: https://artifacts.apis.io/kognic/well-known/kognic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kognic-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kognic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kognic.com/terms-conditions-and-policies
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kognic.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.kognic.com/articles/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kognic.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kognic.com/docs/getting-started/data-reqs
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kognic.com/
- group: other
  href: https://artifacts.apis.io/kognic/hosts/kognic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kognic-hosts.yml
- group: other
  href: https://artifacts.apis.io/kognic/vendors/kognic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kognic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kognic/security/kognic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kognic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kognic.com
coverage:
  checked: '2026-12-19'
  detail: Docs at https://docs.kognic.com render via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.kognic.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Kognic provides a purpose‑built human‑in‑the‑loop annotation platform for autonomous driving. Founded in 2018 in Gothenburg, Sweden, it offers multi‑sensor annotation tools and specialist workforce services for OEMs and Tier 1 suppliers. The platform supports camera, LiDAR and radar data across perception, planning and end‑to‑end model training, delivering high‑quality training data at scale for autonomous vehicle development.
image: https://www.kognic.com/hubfs/kognic-homepage-social-share.jpg
layout: provider
modified: '2026-12-05'
name: Kognic
nav: Providers
network: true
overview: 'Kognic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Annotation, Autonomous Vehicles, Artificial Intelligence, and Data Platform.


  Kognic''s developer surface includes changelog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kognic/kognic-2026-12-08T223238.png
security:
- kind: domain-security
  name: Kognic Domain Security
  slug: kognic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kognic
tags:
- Company
- Annotation
- Autonomous Vehicles
- Artificial Intelligence
- Data Platform
website: https://www.kognic.com
---
