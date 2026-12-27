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
  href: https://artifacts.apis.io/super-retail-group/llms/super-retail-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-retail-group-llms.txt
- group: other
  href: https://artifacts.apis.io/super-retail-group/hosts/super-retail-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/super-retail-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/super-retail-group/integrations/super-retail-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/super-retail-group-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/super-retail-group/vendors/super-retail-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/super-retail-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/super-retail-group/security/super-retail-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-retail-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superretailgroup.com.au/
- group: company
  title: ''
  type: About
  url: https://superretailgroup.com.au/about/
- group: operate
  title: ''
  type: Support
  url: https://superretailgroup.com.au/contact/
- group: company
  title: ''
  type: Investors
  url: https://superretailgroup.com.au/investors/
- group: company
  title: ''
  type: Careers
  url: https://superretailgroup.com.au/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superretailgroup.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superretailgroup.com.au/privacy/
- group: commercial
  href: https://artifacts.apis.io/super-retail-group/terms/super-retail-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/super-retail-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/super-retail-group/privacy/super-retail-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/super-retail-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/super-retail-group/eligibility/super-retail-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/super-retail-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/super-retail-group/data-license/super-retail-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/super-retail-group-data-license.yml
created: '2026-10-22'
description: Super Retail Group is one of Australia and New Zealand's largest retailers, owning four brands — Supercheap Auto (automotive parts and accessories), rebel (sporting goods), BCF (boating, camping and fishing) and Macpac (outdoor apparel and equipment) — with over 750 stores and 16,000 team members. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); the corporate site publishes no developer portal, API documentation or public API.
image: https://superretailgroup.com.au/wp-content/uploads/2024/06/super_retail_group_logo_colour_1_1_1.webp
layout: provider
modified: '2026-10-22'
name: Super Retail Group
nav: Providers
network: true
overview: 'Super Retail Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Australia, New Zealand, and Automotive.


  Super Retail Group''s developer surface includes support and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/super-retail-group/super-retail-group-2026-11-03T144028.png
security:
- kind: domain-security
  name: Super Retail Group Domain Security
  slug: super-retail-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: super-retail-group
tags:
- Company
- Retail
- Australia
- New Zealand
- Automotive
- Sporting Goods
- Outdoor
website: https://superretailgroup.com.au/
---
