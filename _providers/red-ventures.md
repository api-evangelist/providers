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
- group: auth
  href: https://artifacts.apis.io/red-ventures/security/red-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redventures.com/
- group: agent
  href: https://artifacts.apis.io/red-ventures/llms/red-ventures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-ventures-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RedVentures
- group: company
  title: ''
  type: Blog
  url: https://www.redventures.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.redventures.com/blog?format=rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redventures.com/legal/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://www.redventures.com/press
coverage:
  checked: '2026-08-13'
  detail: Red Ventures runs its corporate presence as a Squarespace marketing site with portfolio, careers, press and legal pages only — api./developer./developers./docs.redventures.com do not resolve in DNS, every /.well-known/ path 404s, and the public RedVentures GitHub org is 77 repositories of forked third-party tooling with no API specification and no first-party client SDK.
  evidence:
  - status: 0
    url: https://developer.redventures.com/
  - status: 404
    url: https://www.redventures.com/openapi.json
  - status: 404
    url: https://www.redventures.com/llms.txt
  - status: 404
    url: https://www.redventures.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/RedVentures
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Red Ventures is a privately held digital marketing and media holding company headquartered in Fort Mill, South Carolina, operating a portfolio of high-growth consumer comparison, commerce, education, and content businesses including Bankrate, The Points Guy, Lonely Planet, Allconnect, Sage Home Loans, RV Education, and RV Home Client Services. The company combines proprietary technology, data science, and performance marketing to acquire customers on behalf of its brands and partners. It maintains a public GitHub organization of 77 largely-forked internal engineering repositories and a company blog, but publishes no public developer API program: there is no developer portal, API reference, OpenAPI/AsyncAPI/GraphQL contract, first-party SDK, or served /.well-known/ discovery document on any Red Ventures-controlled host.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-ventures.png
layout: provider
modified: '2026-08-13'
name: Red Ventures
nav: Providers
network: true
overview: 'Red Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Marketing, Digital Marketing, and Portfolio.


  Red Ventures'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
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
screenshot: https://apis.io/screenshots/red-ventures/red-ventures-2026-09-02T153128.png
security:
- kind: domain-security
  name: Red Ventures Domain Security
  slug: red-ventures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: red-ventures
tags:
- Company
- Media
- Marketing
- Digital Marketing
- Portfolio
- Holding Company
- Publishing
- Performance Marketing
- Consumer Finance
- Travel
website: https://www.redventures.com/
---
