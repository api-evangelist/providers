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
  href: https://artifacts.apis.io/lineleap/hosts/lineleap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lineleap-hosts.yml
- group: other
  href: https://artifacts.apis.io/lineleap/vendors/lineleap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lineleap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lineleap.com/terms/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lineleap.com/terms/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://dashboard.lineleap.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.lineleap.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LineLeap
- group: auth
  href: https://artifacts.apis.io/lineleap/security/lineleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lineleap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lineleap.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://dashboard.lineleap.com/mcp
  - status: 403
    url: https://events.lineleap.com/mcp
  - status: 200
    url: https://www.lineleap.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: LineLeap is a mobile-first venue platform that helps users discover, skip lines, pay cover charges, and purchase tickets for bars, clubs, and events. With over 2 million users, the app connects nightlife venues with patrons, offering exclusive deals, seamless payments, and event ticketing, while providing venue owners tools to manage listings and promotions. The service operates across the United States, focusing on enhancing the nightlife experience for both customers and venue operators.
image: https://cdn.prod.website-files.com/671f98decbe1b0be26dcd313/6731d8ce64f403e04cdbc571_Social%20Card%20(1)%20(1)%20(1).jpg
layout: provider
modified: '2026-12-05'
name: LineLeap
nav: Providers
network: true
overview: 'LineLeap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nightlife, Mobile App, Ticketing, and Payments.


  LineLeap''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lineleap/lineleap-2026-12-08T224751.png
security:
- kind: domain-security
  name: LineLeap Domain Security
  slug: lineleap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lineleap
tags:
- Company
- Nightlife
- Mobile App
- Ticketing
- Payments
website: https://www.lineleap.com/
---
