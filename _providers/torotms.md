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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Toro TMS platform providing transportation management features for bulk haulers.
  name: Toro TMS API
  slug: toro-tms-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/torotms/well-known/torotms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torotms-well-known.yml
- group: other
  href: https://artifacts.apis.io/torotms/hosts/torotms-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/torotms-hosts.yml
- group: other
  href: https://artifacts.apis.io/torotms/vendors/torotms-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/torotms-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.torotms.com/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.torotms.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.torotms.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.torotms.com/blog
- group: auth
  href: https://artifacts.apis.io/torotms/security/torotms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torotms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.torotms.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.torotms.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Toro TMS provides a transportation management system tailored for bulk haulers, offering dispatch order management, accounting and payments, driver experience tools, and reporting analytics. The platform helps trucking companies streamline operations, improve efficiency, and reduce manual work through a cloud‑based solution designed for the unique challenges of bulk freight logistics.
image: https://cdn.prod.website-files.com/6712c90adb0671d1854b68e7/6712efab825977f9d229718f_toro-opengraph.png
layout: provider
modified: '2026-12-23'
name: Toro TMS
nav: Providers
network: true
overview: 'Toro TMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Logistics, Trucking, Software, and TMS.


  Toro TMS''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toro TMS Domain Security
  slug: torotms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: torotms
tags:
- Transportation
- Logistics
- Trucking
- Software
- TMS
website: https://www.torotms.com
---
