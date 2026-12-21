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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 6
apis:
- description: Node.js is a JavaScript runtime built on Chrome's V8 engine that powers server-side applications and tooling across the JavaScript ecosystem.
  name: Node.js
  slug: nodejs
- description: Fastify is a fast, low-overhead web framework for Node.js with a strong plugin architecture and built-in JSON Schema validation.
  name: Fastify
  slug: fastify
- description: LoopBack is a highly extensible Node.js and TypeScript framework for building APIs and microservices with built-in OpenAPI support.
  name: LoopBack
  slug: loopback
- description: Electron is a framework for building cross-platform desktop applications with web technologies (Chromium and Node.js).
  name: Electron
  slug: electron
- description: Appium is an open source automation framework for native, hybrid, and mobile web applications, exposing a WebDriver-compatible HTTP API.
  name: Appium
  slug: appium
- description: Express is a fast, unopinionated, minimalist web framework for Node.js used for building HTTP APIs and web applications.
  name: Express
  slug: express
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/openjs-foundation/plans/openjs-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openjs-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openjs-foundation/rate-limits/openjs-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openjs-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openjs-foundation/finops/openjs-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/openjs-foundation-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/nodejs/node/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/nodejs/node/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/nodejs/node/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/nodejs/node/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/nodejs/node/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/openjs-foundation/security/openjs-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openjs-foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openjs-foundation/security/openjs-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openjs-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openjs-foundation
- group: company
  title: OpenJS Foundation
  type: Website
  url: https://openjsf.org/
- group: docs
  title: OpenJS Projects
  type: Documentation
  url: https://openjsf.org/projects
- group: build
  title: OpenJS Foundation GitHub
  type: GitHubOrg
  url: https://github.com/openjs-foundation
- group: build
  title: ''
  type: Integrations
  url: https://openjsf.org/partners
- group: company
  title: ''
  type: Blog
  url: https://openjsf.org/blog/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at typical endpoints on api.nodejs.org (all returned 301 redirects).
  evidence:
  - status: 301
    url: https://api.nodejs.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-16'
description: The OpenJS Foundation is a Linux Foundation project that supports the growth of JavaScript and web technologies through open governance and collaboration. It hosts critical web ecosystem projects including Node.js, jQuery, Electron, webpack, ESLint, Express, Fastify, LoopBack, Appium, Mocha, Jest, and many more.
finops:
- has_sources: false
  method: generated
  name: OpenJS Foundation Finops
  primary_unit: request
  service_category: API
  slug: openjs-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openjs-foundation.png
layout: provider
modified: '2026-07-25'
name: OpenJS Foundation
nav: Providers
network: true
overview: 'OpenJS Foundation is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include JavaScript, Linux Foundation, Node.js, Web, and API Frameworks.


  OpenJS Foundation''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: OpenJS Foundation Plans Pricing
  plan_count: 3
  slug: openjs-foundation-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: OpenJS Foundation Rate Limits
  slug: openjs-foundation-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openjs-foundation/openjs-foundation-2026-06-20T191008.png
security:
- kind: domain-security
  name: OpenJS Foundation Domain Security
  slug: openjs-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenJS Foundation Vulnerability Disclosure
  slug: openjs-foundation-vulnerability-disclosure
  summary_line: no policy recorded
slug: openjs-foundation
tags:
- JavaScript
- Linux Foundation
- Node.js
- Web
- API Frameworks
website: https://openjsf.org/
---
