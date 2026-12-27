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
- description: The FindYourFivePM service provides an interactive map but does not expose a public developer API.
  name: FindYourFivePM API
  slug: findyourfivepm-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/findyourfivepm-com/hosts/findyourfivepm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findyourfivepm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findyourfivepm-com/vendors/findyourfivepm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findyourfivepm-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/findyourfivepm-com/security/findyourfivepm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findyourfivepm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findyourfivepm.com/
- group: company
  title: ''
  type: Blog
  url: https://findyourfivepm.com/blog/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findyourfivepm.com/privacy-policy.html
coverage:
  checked: '2026-11-08'
  detail: FindYourFivePM provides a public website but no developer API or documentation is available.
  evidence:
  - status: 200
    url: https://findyourfivepm.com/
  reason: not-a-software-company
  state: none
created: '2026-11-08'
description: FindYourFivePM provides an interactive map that shows where it is currently 5 PM across more than 200,000 cities worldwide. Users can explore global time zones, discover happy‑hour moments, and share their location on social media. The service aggregates timezone data to create a real‑time visual of the world’s 5 PM moments, offering a fun way to connect with friends and plan virtual gatherings.
image: https://findyourfivepm.com/assets/img/og-image.png
layout: provider
modified: '2026-11-08'
name: FindYourFivePM
nav: Providers
network: true
overview: 'FindYourFivePM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Timezone, Mapping, Social, and Fun.


  FindYourFivePM''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindYourFivePM Domain Security
  slug: findyourfivepm-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: findyourfivepm-com
tags:
- Company
- Timezone
- Mapping
- Social
- Fun
website: https://findyourfivepm.com/
---
