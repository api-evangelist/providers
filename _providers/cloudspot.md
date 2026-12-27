---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cloudspot/plans/cloudspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudspot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cloudspot/llms/cloudspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudspot-llms.txt
- group: auth
  href: https://artifacts.apis.io/cloudspot/well-known/cloudspot-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudspot-help-security.txt
- group: agent
  href: https://artifacts.apis.io/cloudspot/well-known/cloudspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudspot/hosts/cloudspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudspot/vendors/cloudspot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudspot-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudspot/packages/cloudspot-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudspot-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudspot/packages/cloudspot-packages.yml
  title: ''
  type: Packages
  url: packages/cloudspot-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.cloudspot.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudspot.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CloudSpot
- group: auth
  href: https://artifacts.apis.io/cloudspot/security/cloudspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudspot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.cloudspot.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudspot.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudspot.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudspot.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://cloudspot.io/blog
coverage:
  checked: '2026-11-16'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.cloudspot.io/openapi.json
  - status: 200
    url: https://help.cloudspot.io/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: CloudSpot provides an online platform for photographers to create galleries, manage client portals, handle invoicing, and sell prints. The service includes tools for scheduling mini‑sessions, gathering client questionnaires, and building personalized link‑in‑bio pages. It aims to help photographers run their studios professionally, offering contracts, payment processing, and social site integration, all through a secure, cloud‑based solution.
image: https://cdn.prod.website-files.com/642bdf5ceb6485d210b405ae/6a2acaa0a9218f450f1b8c35_open-graph-cloudspot.jpg
layout: provider
modified: '2026-11-16'
name: CloudSpot
nav: Providers
network: true
overview: 'CloudSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photography, Software-as-a-Service, Online Gallery, and Client Portal.


  CloudSpot''s developer surface includes support, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: CloudSpot Plans Pricing
  plan_count: 5
  slug: cloudspot-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CloudSpot Domain Security
  slug: cloudspot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudspot
tags:
- Company
- Photography
- Software-as-a-Service
- Online Gallery
- Client Portal
website: https://cloudspot.io/
---
