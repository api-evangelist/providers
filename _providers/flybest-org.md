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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flybest-org/llms/flybest-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flybest-org-llms.txt
- group: other
  href: https://artifacts.apis.io/flybest-org/hosts/flybest-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flybest-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/flybest-org/vendors/flybest-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flybest-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flybest-org/security/flybest-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flybest-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flybest.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flybest.org/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flybest.org/terms-of-use/
- group: company
  title: ''
  type: Blog
  url: https://flybest.org/en/blog/
coverage:
  checked: '2026-11-08'
  detail: FlyBest provides a consumer booking website with no public API documented.
  evidence:
  - status: 200
    url: https://flybest.org/
  reason: tenant-only
  state: none
created: '2026-11-08'
description: FlyBest is a luxury travel advisory service offering comparison of hotel rates, VIP perks, and bespoke travel experiences. Operated by Virtuoso travel advisor Jay Yan, the platform provides no booking fee and highlights benefits that vary by rate, targeting high-end travelers seeking personalized service.
image: https://flybest.org/wp-content/uploads/2026/09/flybest-jay-yan-virtuoso-travel-advisor.jpg
layout: provider
modified: '2026-11-08'
name: FlyBest
nav: Providers
network: true
overview: 'FlyBest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Luxury, Hotels, Advisory, and Booking.


  FlyBest''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flybest-org/flybest-org-2026-12-08T210215.png
security:
- kind: domain-security
  name: FlyBest Domain Security
  slug: flybest-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flybest-org
tags:
- Travel
- Luxury
- Hotels
- Advisory
- Booking
website: https://flybest.org/
---
