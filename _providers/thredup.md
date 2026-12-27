---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Website
  url: http://www.thredup.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.thredup.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thredup.com/help/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thredup.com/help/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://labs.thredup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thredup
- group: company
  title: ''
  type: Partners
  url: https://www.raas.thredup.com/
- group: agent
  href: https://artifacts.apis.io/thredup/llms/thredup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thredup-llms.txt
- group: auth
  href: https://artifacts.apis.io/thredup/security/thredup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thredup-domain-security.yml
created: '2026-07-17'
description: 'ThredUp (NASDAQ: TDUP) is one of the world''s largest online resale and consignment platforms for secondhand women''s and kids'' clothing, shoes, and accessories. Founded in 2009 and headquartered in Oakland, CA, it lets consumers buy and sell pre-owned fashion via mailed Clean Out Kits, and powers branded recommerce for 60+ retailers through its Resale-as-a-Service (RaaS) platform. ThredUp does not publish a public developer API or OpenAPI; RaaS integrations are arranged through its partner sales team, so this API Evangelist profile captures the company''s public web, engineering, and policy surface rather than a documented API program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thredup.png
layout: provider
modified: '2026-07-21'
name: ThredUp
nav: Providers
network: true
overview: 'ThredUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Resale, Secondhand, and Fashion.


  ThredUp''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.0
  provenance: null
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
screenshot: https://apis.io/screenshots/thredup/thredup-2026-09-02T163614.png
security:
- kind: domain-security
  name: ThredUp Domain Security
  slug: thredup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thredup
tags:
- Company
- E-Commerce
- Resale
- Secondhand
- Fashion
- Consignment
- Sustainability
- Retail
website: http://www.thredup.com/
---
