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
- description: Roamward provides a web and iPhone app for planning scenic road trips; no public machine‑readable API contract was found.
  name: Roamward API
  slug: roamward-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/roamward-app/llms/roamward-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roamward-app-llms.txt
- group: other
  href: https://artifacts.apis.io/roamward-app/hosts/roamward-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roamward-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/roamward-app/vendors/roamward-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roamward-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.roamward.app/dining/california/trust
- group: company
  title: ''
  type: Newsroom
  url: https://www.roamward.app/dining/california/press
- group: auth
  href: https://artifacts.apis.io/roamward-app/security/roamward-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roamward-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roamward.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.roamward.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roamward.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roamward.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.roamward.app/support
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.roamward.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Roamward is a scenic road‑trip planner that lets users discover, plan, and track trips across the United States via a web interface and iPhone app. Operated by Shop480, LLC, the service offers an interactive map of over 6,000 cataloged stops, curated routes, and event guides, while collecting only necessary location data to verify travel progress. Users can save trips, earn badges, and share itineraries without any third‑party advertising or data selling.
image: https://www.roamward.app/art/og/roamward-og.jpg
layout: provider
modified: '2026-11-23'
name: Roamward
nav: Providers
network: true
overview: 'Roamward is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Mapping, Mobile App, Road Trip, and Community.


  Roamward''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roamward Domain Security
  slug: roamward-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roamward-app
tags:
- Travel
- Mapping
- Mobile App
- Road Trip
- Community
website: https://roamward.app/
---
