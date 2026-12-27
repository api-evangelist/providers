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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mizam-app/llms/mizam-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mizam-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mizam-app/well-known/mizam-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mizam-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mizam-app/hosts/mizam-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mizam-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mizam-app/vendors/mizam-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mizam-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.mizam.app/register
- group: auth
  href: https://artifacts.apis.io/mizam-app/security/mizam-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mizam-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mizam.app/
- group: company
  title: ''
  type: Blog
  url: https://mizam.app/blog
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.mizam.app/openapi.json
  - status: 404
    url: https://api.mizam.app/openapi.yaml
  - status: 404
    url: https://api.mizam.app/v1/openapi.json
  - status: 404
    url: https://mizam.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mizam provides a QR menu and digital menu system for restaurants and cafés, enabling table ordering, reservations, kitchen display, and kiosk platforms without installation fees or commissions. The service offers a 14‑day free trial, supports multiple languages, and ensures data ownership and GDPR/KVKK compliance. It integrates with POS systems and allows export of menus in JSON or CSV formats.
image: https://mizam.app/img/og/tr/home.png
layout: provider
modified: '2026-11-18'
name: Mizam
nav: Providers
network: true
overview: 'Mizam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, QR Menu, Digital Menu, Ordering, and Software-as-a-Service.


  Mizam''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mizam Domain Security
  slug: mizam-app-domain-security
  summary_line: TLSv1.3
slug: mizam-app
tags:
- Restaurant
- QR Menu
- Digital Menu
- Ordering
- Software-as-a-Service
website: https://mizam.app/
---
