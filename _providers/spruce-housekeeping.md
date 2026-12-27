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
  href: https://artifacts.apis.io/spruce-housekeeping/hosts/spruce-housekeeping-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spruce-housekeeping-hosts.yml
- group: other
  href: https://artifacts.apis.io/spruce-housekeeping/vendors/spruce-housekeeping-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spruce-housekeeping-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spruce-housekeeping/security/spruce-housekeeping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spruce-housekeeping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getspruce.com
- group: company
  title: ''
  type: About
  url: https://getspruce.com/about/
- group: operate
  title: ''
  type: HelpCenter
  url: https://getspruce.com/faqs/
- group: operate
  title: ''
  type: Support
  url: https://getspruce.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://getspruce.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://getspruce.com/press/
- group: company
  title: ''
  type: Careers
  url: https://getspruce.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getspruce.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getspruce.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spruce-inc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SpruceCrew
coverage:
  checked: '2026-12-24'
  detail: getspruce.com links no developer portal, API docs or spec; the only API host seen, api.getspruce.com (found by inference, not documented), answers its root with a GraphQL-style SERVICE_UNAVAILABLE error and backs Spruce's own resident and property-manager apps, so it was not introspected.
  evidence:
  - status: 200
    url: https://getspruce.com
  - status: 200
    url: https://getspruce.com/faqs/
  - status: 200
    url: https://api.getspruce.com/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Spruce (getspruce.com, which titles its help center "Spruce Housekeeping FAQs") runs an app that lets apartment and multifamily residents book housekeeping, cleanings and chores, either on demand or on a recurring schedule. Property managers offer it as a resident amenity, so they do not have to manage a list of vendors and they get vetted service pros and oversight across the property. Spruce also provides full-service turnover management for short-term and medium-term rental property managers, and it works with local service businesses as its partners. It has iOS and Android apps, a resident web app and portals for property managers. No public developer API is advertised on the site.
image: https://getspruce.com/wp-content/uploads/2020/02/spruce-logo.svg
layout: provider
modified: '2026-12-24'
name: Spruce Housekeeping
nav: Providers
network: true
overview: 'Spruce Housekeeping is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Housekeeping, Cleaning Services, Multifamily, and Property Management.


  Spruce Housekeeping''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spruce Housekeeping Domain Security
  slug: spruce-housekeeping-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spruce-housekeeping
tags:
- Company
- Housekeeping
- Cleaning Services
- Multifamily
- Property Management
- Short-Term Rental
- Home Services
- Consumer App
website: https://getspruce.com
---
