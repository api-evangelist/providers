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
- group: other
  href: https://artifacts.apis.io/buildcon-org/hosts/buildcon-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildcon-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildcon-org/vendors/buildcon-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildcon-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buildcon.org/terms.pdf
- group: auth
  href: https://artifacts.apis.io/buildcon-org/security/buildcon-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildcon-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildcon.org
- group: company
  title: ''
  type: Blog
  url: https://buildcontech.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://buildcontech.com
- group: commercial
  href: https://artifacts.apis.io/buildcon-org/terms/buildcon-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buildcon-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buildcon-org/eligibility/buildcon-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buildcon-org-eligibility.yml
created: '2026-10-25'
description: 'Buildcon (brand: BuildconTech) provides digital construction and logistics solutions, offering the Buildx platform for project tracking, supply chain management, and data-driven decision making. The company leverages extensive industry expertise to deliver software that streamlines construction workflows and optimizes logistics operations, serving clients across the UK and Europe. Their services include construction project management tools, logistics coordination, and consulting for digital transformation in the built environment.'
image: https://buildcontech.com/images/buildcon-construction-and-logistics.jpg
layout: provider
modified: '2026-10-25'
name: Buildcon
nav: Providers
network: true
overview: 'Buildcon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Logistics, Software, and Digital Transformation.


  Buildcon''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/buildcon-org/buildcon-org-2026-11-03T122735.png
security:
- kind: domain-security
  name: Buildcon Domain Security
  slug: buildcon-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buildcon-org
tags:
- Company
- Construction
- Logistics
- Software
- Digital Transformation
website: https://buildcon.org
---
