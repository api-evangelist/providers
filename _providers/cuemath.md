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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cuemath.com/blog/rss/
- group: auth
  href: https://artifacts.apis.io/cuemath/security/cuemath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuemath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cuemath.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cuemath.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.cuemath.com/signup/
- group: start
  title: ''
  type: Login
  url: https://leap.cuemath.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.cuemath.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cuemath.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cuemath.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cuemath.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuemath
- group: agent
  href: https://artifacts.apis.io/cuemath/llms/cuemath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuemath-llms.txt
- group: build
  href: https://artifacts.apis.io/cuemath/packages/cuemath-packages.yml
  title: ''
  type: Packages
  url: packages/cuemath-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cuemath/plans/cuemath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuemath-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cuemath/rate-limits/cuemath-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cuemath-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cuemath/terms/cuemath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuemath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuemath/privacy/cuemath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuemath-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuemath/eligibility/cuemath-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuemath-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cuemath/ai-preferences/cuemath-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cuemath-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cuemath/data-license/cuemath-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuemath-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: 'Cuemath ships only a consumer tutoring product: api.cuemath.com returns 404, no developer or docs subdomain resolves at all, and the single HTTP API found on its infrastructure — app.cuemath.com/api — is a session-cookie application backend that Cuemath''s own llms.txt explicitly lists under "API endpoints not meant for public access".'
  evidence:
  - status: 404
    url: https://api.cuemath.com/
  - status: 404
    url: https://www.cuemath.com/openapi.json
  - status: 401
    url: https://app.cuemath.com/api
  - status: 200
    url: https://www.cuemath.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/cuemath
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: Cuemath is an India-headquartered education technology company founded in 2013 by Manan Khurma that delivers live, one-to-one online math tutoring to students in grades K through 12 across more than 80 countries. Its MathFit framework and LEAP learning platform pair certified tutors with an interactive, gamified curriculum aligned to US Common Core standards, spanning arithmetic, algebra, geometry, pre-calculus, AP calculus and standardized test preparation. Cuemath sells directly to families as a subscription tutoring product; it operates a consumer web and mobile application rather than a developer platform, and publishes no public API, SDK or developer portal.
image: https://d138zd1ktt9iqe.cloudfront.net/static/website-v3/math-fit-teaser-16-9.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cuemath.com over HTTP.
  name: Cuemath MCP Server
  slug: cuemath
modified: '2026-10-06'
name: Cuemath
nav: Providers
network: true
overview: 'Cuemath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Tutoring.


  Cuemath''s developer surface includes pricing, signup flow, engineering blog, support, and 16 more developer resources.'
plans:
- name: Cuemath Plans Pricing
  plan_count: 0
  slug: cuemath-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Cuemath Rate Limits
  slug: cuemath-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuemath/cuemath-2026-09-02T145203.png
security:
- kind: domain-security
  name: Cuemath Domain Security
  slug: cuemath-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cuemath
tags:
- Company
- Education
- EdTech
- E-Learning
- Tutoring
- Mathematics
- K-12
- Consumer Applications
website: https://www.cuemath.com/
---
