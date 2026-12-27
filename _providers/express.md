---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Express is a minimal and flexible Node.js web application framework that provides a robust set of features for web and mobile applications, including routing, middleware support, and HTTP utility meth
  name: Express
  slug: express
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/express/plans/express-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/express-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/express/rate-limits/express-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/express-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/express/finops/express-finops.yml
  title: ''
  type: FinOps
  url: finops/express-finops.yml
- group: auth
  href: https://artifacts.apis.io/express/security/express-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/express-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/express/security/express-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/express-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/express-llc
- group: company
  title: ''
  type: Website
  url: https://expressjs.com
- group: docs
  title: ''
  type: Documentation
  url: https://expressjs.com/en/4x/api.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/expressjs
- group: other
  title: ''
  type: Foundation
  url: https://openjsf.org
- group: commercial
  title: ''
  type: License
  url: https://github.com/expressjs/express/blob/master/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://expressjs.com/feed.xml
created: '2025-01-01'
description: Express is a fast, unopinionated, minimalist web framework for Node.js, providing a robust set of features for building web and mobile applications and APIs. Maintained under the OpenJS Foundation, Express is one of the most widely used HTTP server frameworks in the JavaScript ecosystem.
finops:
- has_sources: false
  method: generated
  name: Express Finops
  primary_unit: request
  service_category: API
  slug: express-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/express.png
layout: provider
modified: '2026-04-28'
name: Express
nav: Providers
network: true
overview: 'Express is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Express.js, Framework, HTTP, Middleware, and Node.js.


  Express'' developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Express Plans Pricing
  plan_count: 3
  slug: express-plans-pricing
press:
- date: ''
  title: Press Releases
  url: https://www.googlecloudpresscorner.com/artificial-intelligence?l=50&o=300
- date: ''
  title: How Amex exploits new AI tools
  url: https://www.paymentsdive.com/news/how-amex-exploits-new-ai-tools/816000/
- date: ''
  title: American Express
  url: https://www.facebook.com/AmericanExpressUS/posts/were-excited-to-share-that-we-have-entered-into-an-agreement-to-acquire-hyper-an/1520164826138743/
- date: ''
  title: Adobe Introduces New AI Assistant in Adobe Express that ...
  url: https://news.adobe.com/news/2025/10/adobe-max-2025-express-ai-assistant
- date: ''
  title: American Express Global Business Travel Unveils New ...
  url: https://www.amexglobalbusinesstravel.com/press-releases/american-express-global-business-travel-unveils-new-initiative-to-drive-ai-innovation-and-governance/
random_paper: 18
rate_limits:
- limit_count: 5
  name: Express Rate Limits
  slug: express-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 15.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/express/express-2026-10-11T185152.png
security:
- kind: domain-security
  name: Express Domain Security
  slug: express-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Express Vulnerability Disclosure
  slug: express-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: express
tags:
- Express.js
- Framework
- HTTP
- Middleware
- Node.js
- Open Source
- Web Framework
- Fortune 1000
website: https://expressjs.com
---
