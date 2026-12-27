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
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dacadoo.com/terms-conditions/
- group: agent
  href: https://artifacts.apis.io/dacadoo/well-known/dacadoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dacadoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/dacadoo/hosts/dacadoo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dacadoo-hosts.yml
- group: other
  href: https://artifacts.apis.io/dacadoo/vendors/dacadoo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dacadoo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dacadoo.com/about/news/
- group: auth
  href: https://artifacts.apis.io/dacadoo/security/dacadoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dacadoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dacadoo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.dacadoo.com/solutions/dhep/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.dacadoo.com/solutions/dhep/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dacadoo.com/book-a-demo-today/
- group: company
  title: ''
  type: Blog
  url: https://www.dacadoo.com/content-hub/blog/
coverage:
  checked: '2026-11-30'
  detail: API documentation page renders via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.dacadoo.com/solutions/dhep/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Dacadoo provides a digital health engagement platform that quantifies health risk, offers personalized wellness guidance, and enables insurers, banks, retailers, employers and health providers to engage customers through data‑driven insights. The platform includes the DHEP API, health score services, risk engine, and white‑label solutions, helping organizations improve wellbeing, reduce costs, and drive loyalty.
image: https://www.dacadoo.com/wp-content/uploads/2024/01/dacadoo-home-featured-image.jpg
layout: provider
modified: '2026-11-30'
name: Dacadoo
nav: Providers
network: true
overview: 'Dacadoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Wellness, Digital Health, and Platform.


  Dacadoo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dacadoo Domain Security
  slug: dacadoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dacadoo
tags:
- Health
- Wellness
- Digital Health
- Platform
website: https://www.dacadoo.com
---
