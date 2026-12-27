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
  href: https://artifacts.apis.io/sessionario-com/hosts/sessionario-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sessionario-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.sessionario.com/signup?lang=de
- group: auth
  href: https://artifacts.apis.io/sessionario-com/security/sessionario-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sessionario-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sessionario.com/
- group: company
  title: ''
  type: Blog
  url: https://sessionario.com/blog/
- group: company
  title: ''
  type: About
  url: https://sessionario.com/about.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sessionario.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sessionario.com/legal/privacy.html
coverage:
  checked: '2026-11-24'
  detail: No public OpenAPI or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.sessionario.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sessionario provides a workshop planning tool that helps trainers, coaches and facilitators schedule multi‑day sessions without manual time calculations. Built on over 30 years of practical experience, the platform stores workshop data in a German‑based database, offers offline editing, and ensures no tracking or data selling. It is a brand of Spark to a Flame Consulting LLP and serves clients such as Mercedes‑Benz, Volkswagen, Philips, and the European Central Bank.
image: https://sessionario.com/assets/og-sessionario.png
layout: provider
modified: '2026-11-24'
name: Sessionario
nav: Providers
network: true
overview: 'Sessionario is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Workshops, Planning, Trainer, Offline, and German Data.


  Sessionario''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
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
    developer_ergonomics: 2.3
    discoverability: 48.2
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sessionario Domain Security
  slug: sessionario-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sessionario-com
tags:
- Workshops
- Planning
- Trainer
- Offline
- German Data
website: https://sessionario.com/
---
