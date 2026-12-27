---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/gannett/hosts/gannett-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gannett-hosts.yml
- group: other
  href: https://artifacts.apis.io/gannett/vendors/gannett-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gannett-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.usatodayco.com/leadership/
- group: auth
  href: https://artifacts.apis.io/gannett/security/gannett-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gannett-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.usatodayco.com/responsible-disclosure-program/
- group: auth
  href: https://artifacts.apis.io/gannett/security/gannett-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gannett-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gannett/well-known/gannett-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gannett-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gannett/llms/gannett-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gannett-llms.txt
- group: design
  href: https://artifacts.apis.io/gannett/conformance/gannett-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gannett-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/gannett/plans/gannett-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gannett-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gannett/rate-limits/gannett-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gannett-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.usatodayco.com
- group: other
  title: ''
  type: USATodayNetwork
  url: https://www.usatoday.com
- group: other
  title: ''
  type: LocaliQ
  url: https://localiq.com
- group: company
  title: ''
  type: Blog
  url: https://localiq.com/blog/
- group: start
  title: ''
  type: Login
  url: https://localiq.com/login/
- group: other
  title: ''
  type: Brands
  url: https://www.usatodayco.com/brands/
- group: company
  title: ''
  type: News
  url: https://www.usatodayco.com/media-room/
- group: company
  title: ''
  type: Careers
  url: https://www.usatodayco.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.usatodayco.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usatodayco.com/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usatodayco.com/terms-and-conditions/
- group: operate
  title: ''
  type: Contact
  url: https://www.usatodayco.com/contact/
coverage:
  checked: '2026-08-13'
  detail: Gannett runs no developer program at all — developer.gannett.com 301s to the www.usatodayco.com corporate homepage and developer.usatoday.com 301s to the www.usatoday.com consumer news site, api.usatoday.com returns 404, and /openapi.json, /swagger.json, /api-docs and /.well-known/agent-card.json miss on every Gannett, USA TODAY and LocaliQ host; the only machine-readable documents it serves are a security.txt, a Global Privacy Control signal and a WordPress-generated llms.txt on the LocaliQ blog.
  evidence:
  - status: 200
    url: https://developer.gannett.com/
  - status: 200
    url: https://developer.usatoday.com/
  - status: 404
    url: https://api.usatoday.com/
  - status: 403
    url: https://www.usatodayco.com/openapi.json
  - status: 404
    url: https://localiq.com/openapi.json
  - status: 200
    url: https://www.usatoday.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-05-04'
description: 'Gannett Co., Inc. is a diversified media and digital marketing solutions company and the publisher of USA TODAY and a network of more than 200 local daily newspapers across the United States. It now presents its corporate identity as USA TODAY Co. — www.gannett.com 301-redirects its corporate pages to www.usatodayco.com, and investors.gannett.com resolves to investors.usatodayco.com. Through the USA TODAY Network and LocaliQ, its digital marketing services arm for small and medium-sized businesses, Gannett delivers news, audience and advertising technology. Gannett publishes no developer portal, no API reference and no machine-readable API contract: developer.gannett.com and developer.usatoday.com both redirect to consumer sites, and no OpenAPI, AsyncAPI, GraphQL, MCP or A2A surface is served on any of its hosts. What it does publish machine-readably is a publisher-side control surface — an RFC 9116 security.txt, a Global Privacy Control signal, an llms.txt on localiq.com,
  and a 958-line robots.txt that denies the major AI crawlers site-wide while re-allowing a commercial subset of shopping, money and sponsor-content paths.'
image: https://www.gannett.com/favicon.ico
layout: provider
modified: '2026-08-13'
name: Gannett
nav: Providers
network: true
overview: 'Gannett is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, News, Publishing, Journalism, and Digital Marketing.


  Gannett''s developer surface includes engineering blog, product news, and 21 more developer resources.'
plans:
- name: Gannett Plans Pricing
  plan_count: 0
  slug: gannett-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Gannett Rate Limits
  slug: gannett-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gannett/gannett-2026-06-20T181644.png
security:
- kind: domain-security
  name: Gannett Domain Security
  slug: gannett-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gannett Vulnerability Disclosure
  slug: gannett-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: gannett
tags:
- Media
- News
- Publishing
- Journalism
- Digital Marketing
- Advertising
- Local Marketing
- Content
website: https://www.usatodayco.com
---
