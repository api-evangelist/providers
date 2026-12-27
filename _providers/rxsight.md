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
  href: https://artifacts.apis.io/rxsight/hosts/rxsight-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rxsight-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxsight/vendors/rxsight-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rxsight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rxsight.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rxsight.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://rxsight.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RxSight
- group: auth
  href: https://artifacts.apis.io/rxsight/security/rxsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rxsight.com
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found on the provider's website or developer subdomains.
  evidence:
  - status: 404
    url: https://rxsight.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RxSight, Inc. develops the Light Adjustable Lens (LAL), the only FDA‑approved intraocular lens that can be customized after cataract surgery. The company provides a suite of products and services for eye care professionals, including the LAL system, Light Delivery Device, and patient support resources. Based in Aliso Viejo, California, RxSight focuses on improving visual outcomes through innovative lens technology and post‑operative customization.
image: https://rxsight.com/wp-content/uploads/2023/04/rxs-feature-image-placeholder.png
layout: provider
modified: '2026-12-20'
name: RxSight
nav: Providers
network: true
overview: 'RxSight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Intraocular Lens and Cataract Surgery.


  RxSight''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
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
security:
- kind: domain-security
  name: RxSight Domain Security
  slug: rxsight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rxsight
tags:
- Intraocular Lens
- Cataract Surgery
website: https://rxsight.com
---
