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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/coles-group/well-known/coles-group-apify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coles-group-apify-security.txt
- group: agent
  href: https://artifacts.apis.io/coles-group/well-known/coles-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coles-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/coles-group/hosts/coles-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coles-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/coles-group/integrations/coles-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coles-group-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/coles-group/security/coles-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coles-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colesgroup.com.au/
- group: other
  title: ''
  type: Shop
  url: https://www.coles.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.colesgroup.com.au/news/?page=media-releases
- group: operate
  title: ''
  type: Support
  url: https://www.colesgroup.com.au/contact-us/?page=contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colesgroup.com.au/public/?page=terms---conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coles.com.au/important-information/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://colescareers.com.au/au/en/home
- group: commercial
  href: https://artifacts.apis.io/coles-group/terms/coles-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coles-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coles-group/privacy/coles-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coles-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/coles-group/data-license/coles-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coles-group-data-license.yml
created: '2026-10-21'
description: 'Coles Group Limited (ASX: COL) is an Australian retailer that operates the Coles supermarket chain (coles.com.au), online grocery shopping with home delivery or click and collect, and a liquor range. Its corporate site describes it as ''a trusted retailer, delivering quality value and service''. The site covers investor relations, sustainability, supplier resources and news. It was added from the apidays Australia 2026 harvest. No public developer portal, API documentation or GitHub organization was found when this record was checked on 2026-10-21.'
image: https://www.coles.com.au/content/dam/coles/global/default-og-image/coles-og-image-1200x627.jpg
layout: provider
modified: '2026-10-21'
name: Coles Group
nav: Providers
network: true
overview: 'Coles Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Supermarkets, Grocery, and E-Commerce.


  Coles Group''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 9.5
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
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coles-group/coles-group-2026-11-03T124834.png
security:
- kind: domain-security
  name: Coles Group Domain Security
  slug: coles-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coles-group
tags:
- Company
- Retail
- Supermarkets
- Grocery
- E-Commerce
- Australia
- Liquor
website: https://www.colesgroup.com.au/
---
