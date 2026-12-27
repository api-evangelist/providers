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
    agentic_commerce: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/citiesocial/llms/citiesocial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citiesocial-llms.txt
- group: agent
  href: https://artifacts.apis.io/citiesocial/well-known/citiesocial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citiesocial-well-known.yml
- group: other
  href: https://artifacts.apis.io/citiesocial/hosts/citiesocial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citiesocial-hosts.yml
- group: other
  href: https://artifacts.apis.io/citiesocial/vendors/citiesocial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citiesocial-vendors.yml
- group: build
  href: https://artifacts.apis.io/citiesocial/packages/citiesocial-packages.yml
  title: ''
  type: SDKs
  url: packages/citiesocial-packages.yml
- group: build
  href: https://artifacts.apis.io/citiesocial/packages/citiesocial-packages.yml
  title: ''
  type: Packages
  url: packages/citiesocial-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.citiesocial.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citiesocial.com/pages/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://www.citiesocial.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://www.citiesocial.com/a/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citiesocial
- group: auth
  href: https://artifacts.apis.io/citiesocial/security/citiesocial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citiesocial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.citiesocial.com
- group: commercial
  href: https://artifacts.apis.io/citiesocial/terms/citiesocial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citiesocial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citiesocial/privacy/citiesocial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citiesocial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citiesocial/eligibility/citiesocial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citiesocial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/citiesocial/data-license/citiesocial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citiesocial-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: The provider's GraphQL endpoint at https://www.citiesocial.com/api/graphql returns JSON but cannot be verified as owned by Citiesocial.
  evidence:
  - status: 200
    url: https://www.citiesocial.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Citiesocial is a Taiwan‑based curated e‑commerce marketplace that connects consumers with premium global brands. Founded in 2011, it offers cross‑border logistics, brand localization, and omni‑channel sales, serving over 600,000 customers across Taiwan, Singapore, Malaysia and Japan. The platform showcases a wide range of lifestyle, tech, fashion and home products, emphasizing quality and curated selections for modern living.
image: http://www.citiesocial.com/cdn/shop/files/cs-og-image-0914_800x800.png?v=1753420633
layout: provider
modified: '2026-10-08'
name: Citiesocial
nav: Providers
network: true
overview: 'Citiesocial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Curated, Taiwan, and Cross-Border.


  Citiesocial''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citiesocial/citiesocial-2026-11-03T124236.png
security:
- kind: domain-security
  name: Citiesocial Domain Security
  slug: citiesocial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citiesocial
tags:
- E-Commerce
- Marketplace
- Curated
- Taiwan
- Cross-Border
website: https://www.citiesocial.com
---
