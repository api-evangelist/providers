---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Crawlee JavaScript SDK is a Node.js/TypeScript library for building reliable web scrapers and crawlers. It provides a family of crawler classes - BasicCrawler, HttpCrawler, CheerioCrawler, JSDOMCr
  name: Crawlee JavaScript SDK
  slug: crawlee-javascript-sdk
- description: The Crawlee Python SDK is a Python library for building reliable web scrapers and crawlers. It offers BasicCrawler, HttpCrawler, BeautifulSoupCrawler, ParselCrawler, PlaywrightCrawler, and Adaptive cr
  name: Crawlee Python SDK
  slug: crawlee-python-sdk
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/crawlee/plans/crawlee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crawlee/rate-limits/crawlee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlee/finops/crawlee-finops.yml
  title: ''
  type: FinOps
  url: finops/crawlee-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apify/crawlee/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apify/crawlee/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/crawlee/security/crawlee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlee-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apify
- group: company
  title: ''
  type: Website
  url: https://crawlee.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlee.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apify
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apify/crawlee
- group: company
  title: ''
  type: Blog
  url: https://crawlee.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apify/crawlee/releases
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/jyEM2PRvMU
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/jyEM2PRvMU
- group: commercial
  title: ''
  type: License
  url: https://github.com/apify/crawlee/blob/master/LICENSE.md
- group: other
  title: ''
  type: Apify
  url: https://apify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crawlee.dev/
- group: agent
  href: https://artifacts.apis.io/crawlee/llms/crawlee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlee-llms.txt
- group: build
  href: https://artifacts.apis.io/crawlee/packages/crawlee-packages.yml
  title: ''
  type: Packages
  url: packages/crawlee-packages.yml
- group: build
  href: https://artifacts.apis.io/crawlee/packages/crawlee-packages.yml
  title: ''
  type: SDKs
  url: packages/crawlee-packages.yml
- group: build
  href: https://artifacts.apis.io/crawlee/cli/crawlee-cli.yml
  title: ''
  type: CLI
  url: cli/crawlee-cli.yml
- group: operate
  href: https://artifacts.apis.io/crawlee/changelog/crawlee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlee-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlee/lifecycle/crawlee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlee-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crawlee/lifecycle/crawlee-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crawlee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlee/conventions/crawlee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlee-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawlee/conformance/crawlee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crawlee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/crawlee/terms/crawlee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlee-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/crawlee/data-license/crawlee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crawlee-data-license.yml
created: '2025-02-08'
description: Crawlee is an open-source web scraping and crawling library maintained by Apify, providing a unified set of crawler classes, request queues, datasets, and key-value stores for building reliable scrapers. It is available for both JavaScript/TypeScript (Node.js) and Python, offering HTTP, Cheerio, JSDOM, LinkeDOM, Puppeteer, Playwright, and Stagehand crawler implementations along with proxy and session management utilities for production-grade scraping.
finops:
- has_sources: true
  method: searched
  name: Crawlee Finops
  primary_unit: ''
  service_category: Open Source Library
  slug: crawlee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crawlee.png
layout: provider
modified: '2026-09-07'
name: Crawlee
nav: Providers
network: true
overview: 'Crawlee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache 2.0, Apify, Browser Automation, Crawlers, and Harvesting.


  Crawlee''s developer surface includes documentation, engineering blog, changelog, CLI, and 26 more developer resources.'
plans:
- name: Crawlee Plans Pricing
  plan_count: 0
  slug: crawlee-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Crawlee Rate Limits
  slug: crawlee-rate-limits
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 5.82
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 26.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 64.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 85.0
  previous_composite: 31.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crawlee/crawlee-2026-06-20T175215.png
security:
- kind: domain-security
  name: Crawlee Domain Security
  slug: crawlee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: crawlee
tags:
- Apache 2.0
- Apify
- Browser Automation
- Crawlers
- Harvesting
- JavaScript
- Node.js
- Open Source
- Playwright
- Puppeteer
- Python
- Web Scraping
- Web
website: https://crawlee.dev/
---
