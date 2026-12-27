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
- description: Developer portal for Machinery Partner providing access to equipment data and services.
  name: Machinery Partner API
  slug: machinery-partner-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/machinery-partner/hosts/machinery-partner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machinery-partner-hosts.yml
- group: other
  href: https://artifacts.apis.io/machinery-partner/vendors/machinery-partner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machinery-partner-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.machinerypartner.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.machinerypartner.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.machinerypartner.com/press/machinery-partner-raises-seed-round
- group: other
  title: ''
  type: Leadership
  url: https://www.machinerypartner.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.machinerypartner.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.machinerypartner.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.machinerypartner.com/blog/referrals-2026
- group: start
  title: ''
  type: GettingStarted
  url: https://www.machinerypartner.com/blog/asphalt-crusher-plant-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MachineryPartner
- group: auth
  href: https://artifacts.apis.io/machinery-partner/security/machinery-partner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machinery-partner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.machinerypartner.com/
coverage:
  checked: '2026-12-06'
  detail: Portal pages render via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://portal.machinerypartner.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Machinery Partner is a heavy‑equipment sales and service company that partners with manufacturers to provide crushers, screeners, conveyors and other aggregate, mining, concrete and recycling machinery. They offer new and pre‑owned equipment, financing, parts, and support for customers across the United States, helping businesses acquire and maintain specialized machinery solutions.
image: https://www.machinerypartner.com/static/twitter_og.png
layout: provider
modified: '2026-12-06'
name: Machinery Partner
nav: Providers
network: true
overview: 'Machinery Partner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Heavy Equipment, Machinery, Sales, and Services.


  Machinery Partner''s developer surface includes changelog, engineering blog, getting-started guide, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/machinery-partner/machinery-partner-2026-12-08T225704.png
security:
- kind: domain-security
  name: Machinery Partner Domain Security
  slug: machinery-partner-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: machinery-partner
tags:
- Company
- Heavy Equipment
- Machinery
- Sales
- Services
- Financing
website: https://www.machinerypartner.com/
---
