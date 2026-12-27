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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/xrlabs/hosts/xrlabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xrlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/xrlabs/vendors/xrlabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xrlabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xrlabs/security/xrlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xrlabs.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://xrlabs.ai/news
- group: operate
  title: ''
  type: Support
  url: https://xrlabs.ai/contact
- group: company
  title: ''
  type: About
  url: https://xrlabs.ai/company
- group: company
  title: ''
  type: Careers
  url: https://xrlabs.ai/company/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xrlabs-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xrlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xrlabs.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: xrlabs.ai/partners describes a "modular, API-friendly architecture" for device makers, but integrations are scoped per partnership agreement with no public API docs, developer portal or contract; OpenAPI/AsyncAPI/GraphQL/MCP discovery on xrlabs.ai and api.xrlabs.ai found nothing.
  evidence:
  - status: 200
    url: https://xrlabs.ai/partners
  - status: 200
    url: https://xrlabs.ai/technology
  - status: 200
    url: https://xrlabs.ai/
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: 'XRlabs (XRlabs Ltd, registered in England and Wales) builds surgical intelligence software for the operating room: a device-agnostic AI layer that runs on equipment hospitals already own and unifies scopes, navigation and intraoperative imaging into one anatomy-aware view. Its products include XRlabs SIM, which reconstructs CT and MRI scans into interactive 3D digital twins in extended reality for surgical planning and rehearsal, and SurgicalOS, which brings that digital twin into the operative view. Backed by Playground Global.'
image: https://xrlabs.ai/og/surgeon-theatre.jpg
layout: provider
modified: '2026-12-24'
name: XRlabs
nav: Providers
network: true
overview: 'XRlabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surgical AI, Medical Devices, Healthcare, and Extended Reality.


  XRlabs'' developer surface includes support and 10 more developer resources.'
plans:
- name: XRlabs Plans Pricing
  plan_count: 0
  slug: xrlabs-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: XRlabs Rate Limits
  slug: xrlabs-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XRlabs Domain Security
  slug: xrlabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xrlabs
tags:
- Company
- Surgical AI
- Medical Devices
- Healthcare
- Extended Reality
- Computer Vision
- Digital Twin
- Neurosurgery
website: https://xrlabs.ai/
---
