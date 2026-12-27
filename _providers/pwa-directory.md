---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Provides access to the PWA Directory catalog of Progressive Web Apps. Documentation is available at the website's API reference page.
  name: PWA Directory API
  slug: pwa-directory-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pwa-directory/plans/pwa-directory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pwa-directory-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pwa-directory/llms/pwa-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pwa-directory-llms.txt
- group: agent
  href: https://artifacts.apis.io/pwa-directory/well-known/pwa-directory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pwa-directory-well-known.yml
- group: other
  href: https://artifacts.apis.io/pwa-directory/hosts/pwa-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pwa-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/pwa-directory/vendors/pwa-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pwa-directory-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pwa.directory/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pwa.directory/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pwa.directory/pricing
- group: company
  title: ''
  type: Blog
  url: https://pwa.directory/blog
- group: auth
  href: https://artifacts.apis.io/pwa-directory/security/pwa-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pwa-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pwa.directory/
coverage:
  checked: '2026-11-22'
  detail: The website renders its API reference via JavaScript, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://pwa.directory
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PWA Directory is the definitive catalog of Progressive Web Apps, offering a searchable collection of over 1,240 installable PWAs across diverse categories. Users can explore app details, install directly from the browser, and benefit from offline capabilities without relying on traditional app stores. The platform emphasizes web standards, accessibility, and seamless user experiences, serving developers and end‑users worldwide.
image: https://pwa.directory/icon.png
layout: provider
modified: '2026-11-22'
name: PWA Directory
nav: Providers
network: true
overview: 'PWA Directory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Progressive Web Apps, Directory, Catalog, Open Web, and Free.


  PWA Directory''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: PWA Directory Plans Pricing
  plan_count: 2
  slug: pwa-directory-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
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
security:
- kind: domain-security
  name: PWA Directory Domain Security
  slug: pwa-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pwa-directory
tags:
- Progressive Web Apps
- Directory
- Catalog
- Open Web
- Free
website: https://pwa.directory/
---
