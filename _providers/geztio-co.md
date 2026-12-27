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
- group: agent
  href: https://artifacts.apis.io/geztio-co/llms/geztio-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geztio-co-llms.txt
- group: other
  href: https://artifacts.apis.io/geztio-co/hosts/geztio-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geztio-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/geztio-co/vendors/geztio-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geztio-co-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://geztio.co/login
- group: other
  title: ''
  type: Leadership
  url: https://geztio.co/product/team
- group: auth
  href: https://artifacts.apis.io/geztio-co/security/geztio-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geztio-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geztio.co/
- group: docs
  title: ''
  type: Documentation
  url: https://geztio.co/docs/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://geztio.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geztio.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geztio.co/legal/policy
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation site contains HTML guides but no publicly accessible OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://geztio.co/docs/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Geztio provides construction project management software that streamlines budgeting, estimating, resource catalogs, unit cost databases, and site progress tracking. The platform offers AI‑driven cost breakdowns, multi‑user collaboration, role‑based access, and integrates material price lists by city. It serves general contractors, subcontractors, developers, and consultants with tools for bids, procurement, and audit‑ready reporting, aiming to reduce spreadsheet errors and improve project financial visibility.
image: https://geztio.co/assets/og-banner-1200x630.png
layout: provider
modified: '2026-11-10'
name: Geztio
nav: Providers
network: true
overview: 'Geztio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Project Management, Estimating, Collaboration, and Software.


  Geztio''s developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geztio-co/geztio-co-2026-12-08T212252.png
security:
- kind: domain-security
  name: Geztio Domain Security
  slug: geztio-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geztio-co
tags:
- Construction
- Project Management
- Estimating
- Collaboration
- Software
website: https://geztio.co/
---
