---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Create and update projects and organize their contents in folders - the top-level container that takeoffs, plans, and estimates hang off of. Modeled from STACK's developer tutorials (POST/PUT /Project
  name: STACK Projects API
  slug: stack-takeoff-projects-api
- description: Upload plan sets and supporting documents into project folders, read file metadata, update file properties, and download plans. Modeled from STACK's developer tutorials (Folders/Files endpoints).
  name: STACK Plans & Files API
  slug: stack-takeoff-plans-files-api
- description: Create takeoffs on a project, list a takeoff's pages, set page scale, and retrieve measured quantities. On-screen takeoff is STACK's core workflow. Modeled from STACK's developer tutorials (CreateTake
  name: STACK Takeoffs API
  slug: stack-takeoff-takeoffs-api
- description: Create, update, and retrieve estimate proposals - turning takeoff quantities into priced line items and a bid. Modeled from STACK's developer tutorials (EstimateProposals endpoints).
  name: STACK Estimates API
  slug: stack-takeoff-estimates-api
- description: Manage items and assemblies attached to takeoffs and retrieve their quantities and costs, so partner tools can pull takeoff/estimating data into invoices, purchase orders, or a separate estimating sys
  name: STACK Items & Assemblies API
  slug: stack-takeoff-items-assemblies-api
- description: Read-only lookup endpoints for cost types, states, and countries used when constructing projects and estimates. Modeled from STACK's developer tutorials (CostTypes, States, Countries).
  name: STACK Reference Data API
  slug: stack-takeoff-reference-data-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/stack-takeoff/security/stack-takeoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stack-takeoff-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stack-construction-technologies
- group: company
  title: ''
  type: Website
  url: https://www.stackct.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stackct.com/developers-docs/
- group: auth
  title: ''
  type: Authentication
  url: https://www.stackct.com/developers-docs-authentication/
- group: start
  title: ''
  type: SignUp
  url: https://www.stackct.com/developers/
- group: commercial
  href: https://artifacts.apis.io/stack-takeoff/plans/stack-takeoff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stack-takeoff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stack-takeoff/rate-limits/stack-takeoff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stack-takeoff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stack-takeoff/finops/stack-takeoff-finops.yml
  title: ''
  type: FinOps
  url: finops/stack-takeoff-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.stackct.com/blog/
created: '2026-07-04'
description: STACK Construction Technologies makes cloud-based preconstruction software for on-screen takeoff and estimating used by contractors across most trades. STACK does expose a real, documented REST API (v2), but access is gated - you must be a STACK customer on an API-Enabled Subscription (or an approved partner) to obtain credentials. Authentication is OAuth 2.0, offered as two-legged (client-credentials, server-to-server) and three-legged (authorization-code, on behalf of a user) flows. Tokens are issued by a per-tenant authorization server (base pattern https://{server}/api/v2). The full endpoint reference sits behind an access request; the API surface catalogued here is modeled from STACK's public developer overview, authentication guide, and tutorials - it is not sourced from an official machine-readable OpenAPI document.
finops:
- has_sources: true
  method: generated
  name: STACK Finops
  primary_unit: ''
  service_category: Construction Software (SaaS)
  slug: stack-takeoff-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stack-takeoff.png
layout: provider
modified: '2026-07-04'
name: STACK
nav: Providers
network: true
overview: 'STACK is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Preconstruction, Takeoff, Estimating, and Construction Technology.


  STACK''s developer surface includes documentation, authentication, signup flow, engineering blog, and 6 more developer resources.'
plans:
- name: STACK Plans Pricing
  plan_count: 4
  slug: stack-takeoff-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: STACK Rate Limits
  slug: stack-takeoff-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stack-takeoff/stack-takeoff-2026-09-02T160710.png
security:
- kind: domain-security
  name: STACK Domain Security
  slug: stack-takeoff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stack-takeoff
tags:
- Construction
- Preconstruction
- Takeoff
- Estimating
- Construction Technology
- Partner API
website: https://www.stackct.com/
---
