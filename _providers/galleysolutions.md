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
- description: Provides digital publishing and content management tools.
  name: Galleysolutions API
  slug: galleysolutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/galleysolutions/hosts/galleysolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galleysolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/galleysolutions/vendors/galleysolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galleysolutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.galleysolutions.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.galleysolutions.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.galleysolutions.com/pricing-test
- group: company
  title: ''
  type: Blog
  url: https://www.galleysolutions.com/blog
- group: auth
  href: https://artifacts.apis.io/galleysolutions/security/galleysolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galleysolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.galleysolutions.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on any discovered host.
  evidence:
  - status: 404
    url: https://api.galleysolutions.com/openapi.json
  - status: 404
    url: https://api.galleysolutions.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Galleysolutions is a technology solutions provider that offers a suite of digital tools for publishing and content management. The company focuses on integrating APIs for workflow automation, document generation, and distribution across multiple platforms. While detailed public information is limited, the stub indicates the organization is listed in secondary-market harvests and is slated for full profiling in the API Evangelist network.
image: http://static1.squarespace.com/static/6007cf1ee5265a1eeaa92165/t/6a95e901299ba568fe1f9e6a/1788209409869/galley-og-1200x630.png?format=1500w
layout: provider
modified: '2026-12-02'
name: Galleysolutions
nav: Providers
network: true
overview: 'Galleysolutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Culinary Resource Planning and Financial Accuracy.


  Galleysolutions'' developer surface includes support, pricing, engineering blog, and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/galleysolutions/galleysolutions-2026-12-08T211322.png
security:
- kind: domain-security
  name: Galleysolutions Domain Security
  slug: galleysolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: galleysolutions
tags:
- Culinary Resource Planning
- Financial Accuracy
website: https://www.galleysolutions.com
---
