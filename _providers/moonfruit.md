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
  href: https://artifacts.apis.io/moonfruit/security/moonfruit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonfruit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonfruit.com
- group: company
  title: ''
  type: Blog
  url: https://moonfruit.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://moonfruit.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://moonfruit.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonfruit.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonfruit.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://moonfruit.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moonfruitsocial/
- group: agent
  href: https://artifacts.apis.io/moonfruit/llms/moonfruit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonfruit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/moonfruit/plans/moonfruit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moonfruit-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/moonfruit/terms/moonfruit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonfruit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonfruit/privacy/moonfruit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonfruit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonfruit/eligibility/moonfruit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonfruit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moonfruit/data-license/moonfruit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonfruit-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'MoonFruit is a WordPress-hosted directory of digital marketing agencies with no developer program of any kind: api., developer. and docs.moonfruit.com are wildcard DNS records that return the 236KB marketing homepage with HTTP 200, every /.well-known/ path 404s, and the only machine-readable surface on the domain is the stock WordPress REST API at /wp-json/ (WordPress core and third-party plugin namespaces only, no first-party MoonFruit namespace, with the bundled MCP Adapter endpoint returning rest_forbidden 401).'
  evidence:
  - status: 200
    url: https://api.moonfruit.com/openapi.json
  - status: 404
    url: https://moonfruit.com/openapi.json
  - status: 404
    url: https://moonfruit.com/.well-known/agent-card.json
  - status: 200
    url: https://moonfruit.com/wp-json/
  - status: 401
    url: https://moonfruit.com/wp-json/mcp/mcp-adapter-default-server
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: MoonFruit is a directory platform that connects businesses with vetted digital marketing agencies worldwide, letting users search and filter agencies by service specialization (SEO, PPC, content marketing, web design, branding, video production and more) and by geographic location across major US cities and international markets such as London and Dubai. Each listing surfaces agency details including location, budget ranges and service descriptions, and agencies can submit or claim their own profiles. The company was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment; as of this pass the live site publishes no public API, developer portal, or programmatic surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moonfruit.png
layout: provider
modified: '2026-08-13'
name: MoonFruit
nav: Providers
network: true
overview: 'MoonFruit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Directory, Marketing Agencies, Digital Marketing, and Marketplace.


  MoonFruit''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
plans:
- name: MoonFruit Plans Pricing
  plan_count: 0
  slug: moonfruit-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moonfruit/moonfruit-2026-08-07T184243.png
security:
- kind: domain-security
  name: MoonFruit Domain Security
  slug: moonfruit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moonfruit
tags:
- Company
- Directory
- Marketing Agencies
- Digital Marketing
- Marketplace
- Websites
website: https://moonfruit.com
---
