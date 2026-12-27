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
api_count: 1
apis:
- description: SONIFI provides hospitality technology solutions but does not expose a public developer API.
  name: SONIFI API
  slug: sonifi-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sonifi-solutions/hosts/sonifi-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sonifi-solutions-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonifisolutions.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonifisolutions.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonifisolutions.com/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.sonifisolutions.com/leadership/
- group: auth
  href: https://artifacts.apis.io/sonifi-solutions/security/sonifi-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonifi-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonifisolutions.com/
created: '2026-12-22'
description: SONIFI Solutions provides technology solutions and managed services for enterprises, including Wi‑Fi network design, interactive TV platforms, digital signage, patient whiteboards, analytics dashboards, and IoT integrations. It serves hospitality brands, healthcare facilities, senior living communities, and commercial businesses, offering installation, maintenance, and 24/7 remote support.
image: https://www.sonifisolutions.com/wp-content/uploads/sites/4/2022/08/corporate-overview-hero-992x500-1.jpeg
layout: provider
modified: '2026-12-22'
name: SONIFI Solutions
nav: Providers
network: true
overview: SONIFI Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Healthcare, Senior Living, Commercial Services, and Wi‑Fi Infrastructure.
random_paper: 21
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SONIFI Solutions Domain Security
  slug: sonifi-solutions-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sonifi-solutions
tags:
- Hospitality
- Healthcare
- Senior Living
- Commercial Services
- Wi‑Fi Infrastructure
- Interactive TV
- Managed Technical Services
website: https://www.sonifisolutions.com/
---
