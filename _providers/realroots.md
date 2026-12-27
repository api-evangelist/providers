---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/realroots/plans/realroots-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realroots-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/realroots/hosts/realroots-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/realroots-hosts.yml
- group: other
  href: https://artifacts.apis.io/realroots/vendors/realroots-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/realroots-vendors.yml
- group: auth
  href: https://artifacts.apis.io/realroots/security/realroots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realroots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.therealroots.com/
- group: company
  title: ''
  type: Blog
  url: https://www.therealroots.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.therealroots.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.therealroots.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.therealroots.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.therealroots.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.therealroots.com/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.therealroots.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/therealroots/
coverage:
  checked: '2026-12-23'
  detail: RealRoots is a consumer women's-friendship app (therealroots.com, iOS and Android); its site, sitemap and FAQ link no developer docs, API reference or SDK, its GitHub org lists no public repos, and no OpenAPI, GraphQL, MCP or agent card answered on www.therealroots.com or www.realroots.com.
  evidence:
  - status: 200
    url: http://www.realroots.com
  - status: 200
    url: https://www.therealroots.com/sitemap.xml
  - status: 404
    url: https://www.therealroots.com/llms.txt
  - status: 200
    url: https://www.therealroots.com/faq
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'RealRoots is a women''s community for real-life friendships: members take a short matching survey, are placed in a small group of compatible women in their city, and meet in person through a six-week series of guided, curated experiences led by a RealRoots guide, followed by membership in IRL social clubs, 1:1 matches and an online forum. It runs through iOS and Android apps and the therealroots.com website, and is backed by Y Combinator. RealRoots publishes no public API or developer program.'
image: https://www.therealroots.com/Logo.svg
layout: provider
modified: '2026-12-23'
name: RealRoots
nav: Providers
network: true
overview: 'RealRoots is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Social, Friendship, and Community.


  RealRoots'' developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
plans:
- name: RealRoots Plans Pricing
  plan_count: 3
  slug: realroots-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RealRoots Domain Security
  slug: realroots-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realroots
tags:
- Company
- Consumer
- Social
- Friendship
- Community
- Mobile App
- Event
website: https://www.therealroots.com/
---
