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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing schema for Edifice Health services.
  name: Edifice Health GraphQL API
  slug: edifice-health-graphql-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/edifice-health/conformance/edifice-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edifice-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edifice-health/llms/edifice-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edifice-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/edifice-health/well-known/edifice-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edifice-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/edifice-health/hosts/edifice-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edifice-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/edifice-health/vendors/edifice-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edifice-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edifice-health/security/edifice-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edifice-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edificehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://edificehealth.com/pages/science
- group: company
  title: ''
  type: Blog
  url: https://edificehealth.com/blogs/news
- group: other
  title: ''
  type: Team
  url: https://edificehealth.com/pages/team
- group: operate
  title: ''
  type: Contact
  url: https://edificehealth.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edificehealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edificehealth.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://edificehealth.com/policies/refund-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://edificehealth.com/pages/iage
created: '2026-11-30'
description: Edifice Health provides the Inflammatory Age (iAge) test, an at‑home assessment of systemic chronic inflammation. The company offers test bundles, virtual clinical consultations, and publishes scientific research, blog content, and XPRIZE Healthspan partnership information. Based in San Mateo, CA, Edifice Health operates a CLIA‑certified lab and serves customers across the continental United States.
image: http://edificehealth.com/cdn/shop/files/2026-07-21-edifice-og-image-1200x630.png?v=1784684235
layout: provider
modified: '2026-11-30'
name: Edifice Health
nav: Providers
network: true
overview: 'Edifice Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Diagnostics, Inflammation, and At-Home Testing.


  Edifice Health''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edifice Health Domain Security
  slug: edifice-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edifice-health
tags:
- Company
- Health
- Diagnostics
- Inflammation
- At-Home Testing
website: https://edificehealth.com/
---
