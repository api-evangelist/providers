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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/integrated-projects/llms/integrated-projects-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/integrated-projects-llms.txt
- group: agent
  href: https://artifacts.apis.io/integrated-projects/well-known/integrated-projects-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/integrated-projects-well-known.yml
- group: other
  href: https://artifacts.apis.io/integrated-projects/hosts/integrated-projects-hosts.yml
  title: ''
  type: Hosts
  url: hosts/integrated-projects-hosts.yml
- group: other
  href: https://artifacts.apis.io/integrated-projects/vendors/integrated-projects-vendors.yml
  title: ''
  type: Vendors
  url: vendors/integrated-projects-vendors.yml
- group: auth
  href: https://artifacts.apis.io/integrated-projects/security/integrated-projects-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integrated-projects-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.integratedprojects.com/
coverage:
  checked: '2026-12-04'
  detail: No public API documentation or machine‑readable contract was found for Integrated Projects.
  evidence:
  - status: 200
    url: https://www.integratedprojects.com/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Integrated Projects Pty Ltd provides project management and managing contractor services to the commercial construction sector in Australia, with particular expertise in hospitality projects. They oversee all phases from feasibility and design through construction, offering flexible delivery models including direct construction, guaranteed maximum price contracts, and third‑party builder coordination. Their portfolio includes numerous community, sporting, and hospitality developments across New South Wales.
layout: provider
modified: '2026-12-04'
name: Integrated Projects
nav: Providers
network: true
overview: Integrated Projects is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Project Management, Hospitality, and Australia.
random_paper: 22
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/integrated-projects/integrated-projects-2026-12-08T220852.png
security:
- kind: domain-security
  name: Integrated Projects Domain Security
  slug: integrated-projects-domain-security
  summary_line: TLSv1.3 · HSTS
slug: integrated-projects
tags:
- Company
- Construction
- Project Management
- Hospitality
- Australia
website: https://www.integratedprojects.com/
---
