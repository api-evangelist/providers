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
api_count: 1
apis:
- description: API for Matterhealth0556 accessed via the developer portal. Documentation requires login.
  name: MatterHealth API
  slug: matterhealth-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/matterhealth0556/well-known/matterhealth0556-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matterhealth0556-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matter.health/privacy
- group: other
  title: ''
  type: Leadership
  url: https://matter.health/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.matter.health/
- group: company
  title: ''
  type: Blog
  url: https://blog.matter.health/
- group: other
  href: https://artifacts.apis.io/matterhealth0556/hosts/matterhealth0556-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matterhealth0556-hosts.yml
- group: other
  href: https://artifacts.apis.io/matterhealth0556/vendors/matterhealth0556-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matterhealth0556-vendors.yml
- group: auth
  href: https://artifacts.apis.io/matterhealth0556/security/matterhealth0556-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matterhealth0556-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matter.health
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/matterhealth0556
  reason: auth-required
  state: gated
created: '2026-12-15'
description: MATTER is a Chicago‑based healthcare incubator that provides programs, resources and a network for entrepreneurs, corporations and investors developing digital health solutions. It offers startup incubation, community collaboration spaces and corporate innovation services to help participants source, co‑develop and scale healthcare technologies.
image: https://matter.imgix.net/uploads/GenericBlogHero.JPG?ixlib=jekyll-1.1.0&w=400
layout: provider
modified: '2026-12-15'
name: Matterhealth0556
nav: Providers
network: true
overview: 'Matterhealth0556 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare Incubator, Startup Resources, Corporate Innovation, Digital Health, and Investor Network.


  Matterhealth0556''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.9
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Matterhealth0556 Domain Security
  slug: matterhealth0556-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matterhealth0556
tags:
- Healthcare Incubator
- Startup Resources
- Corporate Innovation
- Digital Health
- Investor Network
- Community Nexus
website: https://matter.health
---
