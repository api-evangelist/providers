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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Maqui provides marketing integration APIs (Google Ads, Meta Ads, analytics, tracking, SEO/GEO, CRO).
  name: Maqui API
  slug: maqui-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/somosmaqui-com/security/somosmaqui-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/somosmaqui-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/somosmaqui-com/llms/somosmaqui-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/somosmaqui-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/somosmaqui-com/well-known/somosmaqui-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/somosmaqui-com-security.txt
- group: agent
  href: https://artifacts.apis.io/somosmaqui-com/well-known/somosmaqui-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/somosmaqui-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/somosmaqui-com/hosts/somosmaqui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/somosmaqui-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/somosmaqui-com/vendors/somosmaqui-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/somosmaqui-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://somosmaqui.com/privacidad
- group: company
  title: ''
  type: Blog
  url: https://somosmaqui.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/somosmaqui
- group: auth
  href: https://artifacts.apis.io/somosmaqui-com/security/somosmaqui-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/somosmaqui-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/somosmaqui-com/security/somosmaqui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somosmaqui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://somosmaqui.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.somosmaqui.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Maqui is a Chilean performance marketing agency that connects Google Ads, Meta Ads, analytics, tracking, SEO/GEO and CRO to improve measurable results for businesses. The agency focuses on digital marketing, performance optimization, and data-driven strategies to drive acquisition, measurement and conversion.
image: https://somosmaqui.com/opengraph-image
layout: provider
modified: '2026-11-25'
name: Maqui
nav: Providers
network: true
overview: 'Maqui is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Performance Marketing, SEO, Analytics, Ecommerce Marketing, and Latin America.


  Maqui''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maqui Domain Security
  slug: somosmaqui-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maqui Vulnerability Disclosure
  slug: somosmaqui-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: somosmaqui-com
tags:
- Performance Marketing
- SEO
- Analytics
- Ecommerce Marketing
- Latin America
website: https://somosmaqui.com/
---
