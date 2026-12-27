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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Agile Ticketing platform, documented at the Help Center. No machine‑readable OpenAPI spec was found.
  name: Agile Ticketing API
  slug: agile-ticketing-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agile-ticketing/llms/agile-ticketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agile-ticketing-llms.txt
- group: other
  href: https://artifacts.apis.io/agile-ticketing/hosts/agile-ticketing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agile-ticketing-hosts.yml
- group: other
  href: https://artifacts.apis.io/agile-ticketing/vendors/agile-ticketing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agile-ticketing-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agiletix.com/privacy-statement
- group: start
  title: ''
  type: GettingStarted
  url: https://help.agiletix.com/en_US/agile-ticketing-solutions-begin-here/group-pay-setup-and-use
- group: docs
  title: ''
  type: Documentation
  url: https://help.agiletix.com/
- group: auth
  href: https://artifacts.apis.io/agile-ticketing/security/agile-ticketing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agile-ticketing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agiletix.com/
- group: operate
  title: ''
  type: Support
  url: https://support.agiletix.com/auth/v3/signin?brand_id=38784&locale=en-us&return_to=https%3A%2F%2Fsupport.agiletix.com%2Fhc%2Fen-us&role=end_user
- group: company
  title: ''
  type: Blog
  url: https://agiletix.com/blogs/
- group: other
  href: https://artifacts.apis.io/agile-ticketing/privacy/agile-ticketing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agile-ticketing-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Help Center pages provide documentation but no OpenAPI spec was discovered despite probing known paths.
  evidence:
  - status: 200
    url: https://support.agiletix.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Agile Ticketing Solutions provides a cloud‑based ticketing platform for venues, events, and hospitality venues, enabling online ordering of food, drinks, memberships, passes, and donations. Their platform integrates with POS, supports kiosk ordering, and offers Zapier integration for workflow automation, aiming to boost per‑capita spend and improve guest experiences.
image: https://agiletix.com/wp-content/uploads/2026/07/belcourt-logo.png
layout: provider
modified: '2026-10-27'
name: Agile Ticketing
nav: Providers
network: true
overview: 'Agile Ticketing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Hospitality, Event, and Point-of-Sale.


  Agile Ticketing''s developer surface includes getting-started guide, documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agile-ticketing/agile-ticketing-2026-11-03T120419.png
security:
- kind: domain-security
  name: Agile Ticketing Domain Security
  slug: agile-ticketing-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agile-ticketing
tags:
- Company
- Ticketing
- Hospitality
- Event
- Point-of-Sale
website: https://agiletix.com/
---
