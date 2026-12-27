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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dicks-sporting-goods/security/dicks-sporting-goods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dicks-sporting-goods-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dickssportinggoods
- group: company
  title: ''
  type: Website
  url: https://www.dickssportinggoods.com
- group: build
  href: https://artifacts.apis.io/dicks-sporting-goods/packages/dicks-sporting-goods-packages.yml
  title: ''
  type: Packages
  url: packages/dicks-sporting-goods-packages.yml
- group: auth
  href: https://artifacts.apis.io/dicks-sporting-goods/security/dicks-sporting-goods-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dicks-sporting-goods-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/dickssportinggoods
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dickssportinggoods.com/s/policy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dickssportinggoods.com/s/policy/terms-of-use
coverage:
  checked: '2026-09-06'
  detail: 'DICK''S ships software only as end-user storefront and app experiences: there is no developer portal, no API reference and no SDK anywhere, api. and developer.dickssportinggoods.com do not resolve in DNS, and the storefront returns the identical Angular app shell with HTTP 200 for /openapi.json, /llms.txt, /apis.json and a negative-control path that cannot exist — so every apparent hit is a soft 404.'
  evidence:
  - status: 200
    url: https://www.dickssportinggoods.com/.well-known/dicks-sporting-goods-negative-control-7f3ab91c.json
  - status: 200
    url: https://www.dickssportinggoods.com/openapi.json
  - status: 200
    url: https://www.dickssportinggoods.com/llms.txt
  - status: 0
    url: https://api.dickssportinggoods.com/openapi.json
  - status: 0
    url: https://developer.dickssportinggoods.com/openapi.json
  - status: 403
    url: https://www.dickssportinggoods.com/s/policy/privacy-policy
  - status: 200
    url: https://bugcrowd.com/engagements/dickssportinggoods
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'DICK''S Sporting Goods is a Fortune 500 omni-channel sporting goods retailer selling sports equipment, apparel, footwear and accessories across the DICK''S, House of Sport, Golf Galaxy, Public Lands and Going Going Gone banners. It publishes no developer portal, no API reference and no machine-readable contract: the storefront is an Angular single-page app that answers HTTP 200 with the same shell for every path, and neither api. nor developer.dickssportinggoods.com resolves in DNS. Its B2B integration surface is X12 EDI over AS2/SFTP through third-party trading networks, with vendor guidelines handed out as PDFs. The company does run a named Vulnerability Disclosure Program on Bugcrowd.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dicks-sporting-goods.png
layout: provider
modified: '2026-09-06'
name: Dick's Sporting Goods
nav: Providers
network: true
overview: Dick's Sporting Goods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Sporting Goods, Fortune 500, E-Commerce, and Omnichannel Commerce.
press:
- date: ''
  title: DICK'S Sporting Goods Partners with Adobe to Transform ...
  url: https://www.businesswire.com/news/home/20260421672910/en/DICKS-Sporting-Goods-Partners-with-Adobe-to-Transform-the-Athlete-Experience-with-AI
- date: ''
  title: AI Impact on Retail Traffic with Loni Stark
  url: https://www.linkedin.com/posts/schwab-network_adobes-loni-stark-breaks-down-how-ai-is-activity-7452401605628301312-SoaA
- date: ''
  title: DICK'S Sporting Goods thinks AI should help you buy ...
  url: https://www.reddit.com/r/ArtificialInteligence/comments/1tkxwhj/dicks_sporting_goods_thinks_ai_should_help_you/
- date: ''
  title: What 10 retail executives have to say about AI
  url: https://www.retaildive.com/news/retail-executives-artificial-intelligence-nrf/809654/
- date: ''
  title: How DICK'S Sporting Goods uses AI to elevate team skills
  url: https://eightfold.ai/blog/how-dicks-sporting-goods-uses-ai-to-elevate-team-skills-in-a-changing-workplace/
random_paper: 2
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dicks-sporting-goods/dicks-sporting-goods-2026-06-20T180011.png
security:
- kind: domain-security
  name: Dick's Sporting Goods Domain Security
  slug: dicks-sporting-goods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dick's Sporting Goods Vulnerability Disclosure
  slug: dicks-sporting-goods-vulnerability-disclosure
  summary_line: Hackerone · security.txt
slug: dicks-sporting-goods
tags:
- Retail
- Sporting Goods
- Fortune 500
- E-Commerce
- Omnichannel Commerce
- Consumer Goods
website: https://www.dickssportinggoods.com
---
