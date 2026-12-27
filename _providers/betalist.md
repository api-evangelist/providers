---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - https://betalist.com/support
  - authentication/betalist-authentication.yml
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
api_count: 1
apis:
- description: Read-only REST API over the BetaList startup directory. Three documented collections — startups (list + detail, filterable by region_id and market_id), regions (list + detail), and markets (list; mark
  name: BetaList API
  slug: betalist-api
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/betalist/security/betalist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betalist-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://gist.github.com/marckohlbrugge/5a29bf1ba628bb4ca960
- group: docs
  title: ''
  type: APIReference
  url: https://gist.github.com/marckohlbrugge/5a29bf1ba628bb4ca960
- group: auth
  href: https://artifacts.apis.io/betalist/authentication/betalist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betalist-authentication.yml
- group: design
  href: https://artifacts.apis.io/betalist/conventions/betalist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/betalist-conventions.yml
- group: design
  href: https://artifacts.apis.io/betalist/data-model/betalist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betalist-data-model.yml
- group: design
  href: https://artifacts.apis.io/betalist/lifecycle/betalist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/betalist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/betalist/conformance/betalist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betalist-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/betalist/plans/betalist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betalist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betalist/rate-limits/betalist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betalist-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/betalist/packages/betalist-packages.yml
  title: ''
  type: Packages
  url: packages/betalist-packages.yml
- group: agent
  href: https://artifacts.apis.io/betalist/llms/betalist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betalist-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://betalist.com/advertise
- group: start
  title: ''
  type: SignUp
  url: https://betalist.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://betalist.com/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betalist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betalist.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://feeds.feedburner.com/BetaList
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betalist
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beta-list
- group: company
  title: ''
  type: Website
  url: https://betalist.com/
- group: other
  title: ''
  type: Submit
  url: https://betalist.com/submit
- group: operate
  title: ''
  type: FAQ
  url: https://betalist.com/faq
- group: operate
  title: ''
  type: Support
  url: https://betalist.com/support
- group: company
  title: ''
  type: Newsletter
  url: https://betalist.com/newsletter
- group: other
  title: ''
  type: X
  url: https://x.com/betalist
- group: commercial
  href: https://artifacts.apis.io/betalist/terms/betalist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betalist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betalist/privacy/betalist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betalist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betalist/eligibility/betalist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betalist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/betalist/data-license/betalist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betalist-data-license.yml
created: '2026-04-19'
description: BetaList is a platform for discovering upcoming internet startups and getting early access to innovative products before they go mainstream. Founded in 2010, BetaList curates pre-launch and recently launched startups across categories including SaaS, AI tools, analytics, developer tools, and more. Startups gain exposure through the BetaList website, daily email newsletter, and social media channels. BetaList also operates a small read-only REST API at api.betalist.com/v1 covering startups, regions, and markets; its documentation is published publicly as a GitHub gist by founder Marc Kohlbrugge and linked from the BetaList support page, but access tokens are issued case-by-case on request rather than self-service.
features:
- description: Browse early-stage startups across SaaS, AI, analytics, developer tools, and dozens of other categories.
  name: Startup Discovery
- description: Receive a daily digest of the newest startups curated by the BetaList team.
  name: Daily Newsletter
- description: Get early access to products before they officially launch to the public.
  name: Early Access
- description: Founders can submit their startups for free or pay for expedited review and featuring.
  name: Startup Submissions
- description: Discover trending and recently featured startups across all categories.
  name: Trending Startups
- description: Search and filter startups by category, keywords, or launch date.
  name: Search and Browse
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betalist.png
layout: provider
modified: '2026-08-13'
name: BetaList
nav: Providers
network: true
overview: 'BetaList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Startups, Beta Testing, Product Discovery, Early Adopters, and Newsletters.


  BetaList''s developer surface includes documentation, API reference, authentication, pricing, signup flow, engineering blog, FAQ, and 23 more developer resources.'
plans:
- name: BetaList Plans Pricing
  plan_count: 0
  slug: betalist-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: BetaList Rate Limits
  slug: betalist-rate-limits
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betalist/betalist-2026-06-20T173202.png
security:
- kind: authentication
  name: BetaList Authentication
  slug: betalist-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BetaList Domain Security
  slug: betalist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: betalist
tags:
- Startups
- Beta Testing
- Product Discovery
- Early Adopters
- Newsletters
- Startup Directory
- Company Data
- Product Launches
use_cases:
- description: Find and sign up for access to new products before they launch to the general public.
  name: Early Adopter Discovery
- description: Research early-stage startups and emerging companies across technology verticals.
  name: Startup Research
- description: Gain initial visibility and early adopter feedback by submitting a startup to BetaList.
  name: Founder Marketing
- description: Discover early-stage companies and track emerging trends in startup categories.
  name: Investor Scouting
- description: Reach the BetaList audience of engaged early adopters through newsletter featuring.
  name: Newsletter Growth
website: https://betalist.com/
---
