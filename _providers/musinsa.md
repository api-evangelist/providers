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
  href: https://artifacts.apis.io/musinsa/llms/musinsa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musinsa-llms.txt
- group: other
  href: https://artifacts.apis.io/musinsa/hosts/musinsa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musinsa-hosts.yml
- group: other
  href: https://artifacts.apis.io/musinsa/vendors/musinsa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musinsa-vendors.yml
- group: build
  href: https://artifacts.apis.io/musinsa/packages/musinsa-packages.yml
  title: ''
  type: SDKs
  url: packages/musinsa-packages.yml
- group: build
  href: https://artifacts.apis.io/musinsa/packages/musinsa-packages.yml
  title: ''
  type: Packages
  url: packages/musinsa-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.musinsa.com/
- group: auth
  href: https://artifacts.apis.io/musinsa/security/musinsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musinsa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.musinsa.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/musinsa-tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/musinsa
coverage:
  checked: '2026-12-10'
  detail: Access to OpenAPI spec at https://api.musinsa.com/openapi.json returns HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.musinsa.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: MUSINSA is South Korea's leading online fashion platform, founded in 2001 by Cho Man-ho as a streetwear community and now operating a marketplace that connects more than 10,000 brands with over 16 million members. The company reported roughly USD 3.3 billion in GMV and USD 907 million in revenue for 2024, returned to operating profit, and is pursuing a KOSPI IPO. MUSINSA runs domestic and global storefronts (musinsa.com, global.musinsa.com), a partner/seller program for K-fashion brands, and an engineering organization that publishes on the MUSINSA tech blog. It has raised funding from investors including KKR, Sequoia/Peak XV (formerly Sequoia Capital China / HongShan) and IMM Investment. No genuine public product/developer API or OpenAPI-backed developer portal was found during enrichment; a corporate CMS Swagger UI at dev-api.corp.musinsa.com is an internal tool (its public spec still points at the Swagger petstore demo), so this profile captures company identity and domain-security
  posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/musinsa.png
layout: provider
modified: '2026-07-20'
name: MUSINSA
nav: Providers
network: true
overview: 'MUSINSA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Fashion, E-Commerce, and Marketplace.


  MUSINSA''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/musinsa/musinsa-2026-08-07T184449.png
security:
- kind: domain-security
  name: MUSINSA Domain Security
  slug: musinsa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: musinsa
tags:
- Company
- Technology
- Fashion
- E-Commerce
- Marketplace
- Retail
- South Korea
- Apparel
website: https://www.musinsa.com
---
