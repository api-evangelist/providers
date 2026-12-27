---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.quad.com/solutions/technology/at-home-connect
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/quad-graphics/security/quad-graphics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quad-graphics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quad.com
- group: agent
  title: ''
  type: LlmsText
  url: https://quad.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.quad.com/feed
- group: agent
  href: https://artifacts.apis.io/quad-graphics/llms/quad-graphics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quad-graphics-llms.txt
- group: auth
  href: https://artifacts.apis.io/quad-graphics/authentication/quad-graphics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quad-graphics-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/quad-graphics/plans/quad-graphics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quad-graphics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quad-graphics/rate-limits/quad-graphics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quad-graphics-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://www.quad.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quad.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quad.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuadGraphics
- group: start
  title: ''
  type: Login
  url: https://athomeconnect.quad.com/
- group: commercial
  href: https://artifacts.apis.io/quad-graphics/terms/quad-graphics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quad-graphics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quad-graphics/privacy/quad-graphics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quad-graphics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quad-graphics/eligibility/quad-graphics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quad-graphics-eligibility.yml
coverage:
  checked: '2026-08-13'
  detail: Quad markets an At-Home Connect API for triggering direct mail from CRM and marketing automation platforms but publishes no reference for it — the product page's only next step is a contact form to "see if you qualify for early access", and the one reachable Quad API host, api.postal.quad.com, answers 403 to anonymous requests with no WWW-Authenticate challenge and real 404s on every spec path.
  evidence:
  - status: 200
    url: https://www.quad.com/solutions/technology/at-home-connect
  - status: 403
    url: https://api.postal.quad.com/
  - status: 404
    url: https://api.postal.quad.com/openapi.json
  - status: 401
    url: https://connect.qg.com/swagger.json
  reason: sales-gate
  state: gated
created: '2026-03-24'
description: 'Quad (NYSE: QUAD), formerly Quad/Graphics, is a Sussex, Wisconsin marketing experience company that pairs one of North America''s largest commercial printing platforms with data, creative, media and marketing-technology services. Its offer spans audience targeting and consumer analytics, creative and content production through its Betty agency, omnichannel media planning and placement through its Rise agency, catalog, magazine, direct mail and packaging production, in-store retail media displays, postal optimization and logistics, and the QuadMed employee health business. Quad markets three named marketing-technology platforms — At-Home Connect for automated triggered direct mail, Local Connect for multi-location marketing, and In-Store Connect for retail media — and advertises API integration with CRM and marketing-automation platforms for At-Home Connect, but publishes no developer portal, API reference or machine-readable specification for any of them.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quad-graphics.png
layout: provider
modified: '2026-08-13'
name: Quad/Graphics
nav: Providers
network: true
overview: 'Quad/Graphics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Print, Media, Advertising, and Direct Mail.


  Quad/Graphics'' developer surface includes engineering blog, authentication, support, and 13 more developer resources.'
plans:
- name: Quad/Graphics Plans Pricing
  plan_count: 0
  slug: quad-graphics-plans-pricing
press:
- date: ''
  title: Quad Announces Participation in the Rosenblatt Virtual ...
  url: https://www.prnewswire.com/news-releases/quad-announces-participation-in-the-rosenblatt-virtual-technology-summit-the-age-of-ai-302776617.html
- date: ''
  title: Quad names Dave Honan President alongside COO role
  url: https://www.stocktitan.net/sec-filings/QUAD/8-k-quad-graphics-inc-reports-material-event-363415c2f882.html
- date: ''
  title: '99.1'
  url: https://www.sec.gov/Archives/edgar/data/1481792/000148179226000088/pressreleaseex991q12026.htm
- date: ''
  title: Quad & Google Cloud to launch AI-powered marketing ...
  url: https://www.quad.com/newsroom/quad-and-google-cloud-to-launch-next-generation-ai-powered-marketing-solutions
- date: ''
  title: Quad makes audience creation easier, faster and more ...
  url: https://www.prnewswire.com/news-releases/quad-makes-audience-creation-easier-faster-and-more-precise-with-natural-language-ai-prompts-powered-by-snowflake-302578665.html
random_paper: 1
rate_limits:
- limit_count: 0
  name: Quad/Graphics Rate Limits
  slug: quad-graphics-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quad-graphics/quad-graphics-2026-06-20T192354.png
security:
- kind: authentication
  name: Quad/Graphics Authentication
  slug: quad-graphics-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Quad/Graphics Domain Security
  slug: quad-graphics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quad-graphics
tags:
- Marketing
- Print
- Media
- Advertising
- Direct Mail
- Marketing Technology
- Retail Media
- Packaging
- Data
website: https://www.quad.com
---
