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
  href: https://artifacts.apis.io/node-js/security/node-js-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/node-js-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/node-js/security/node-js-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/node-js-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openjs-foundation
- group: company
  title: ''
  type: Website
  url: https://nodejs.org/
- group: docs
  title: ''
  type: Documentation
  url: https://nodejs.org/en/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodejs
- group: other
  title: ''
  type: Repository
  url: https://github.com/nodejs/node
- group: company
  title: ''
  type: Blog
  url: https://nodejs.org/en/feed/blog.xml
created: '2025-01-01'
description: Node.js is a JavaScript runtime built on Chrome's V8 engine that enables server-side execution of JavaScript. It uses an event-driven, non-blocking I/O model that makes it efficient for building scalable network applications, APIs, and real-time services. Node.js itself is a runtime and standard library, not an API service, so no OpenAPI specification is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/node-js.png
layout: provider
modified: '2026-04-28'
name: Node.js
nav: Providers
network: true
overview: 'Node.js is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include JavaScript, Node.js, Runtime, and Server-Side.


  Node.js'' developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 28.6
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/node-js/node-js-2026-06-20T190349.png
security:
- kind: domain-security
  name: Node.js Domain Security
  slug: node-js-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Node.js Vulnerability Disclosure
  slug: node-js-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: node-js
tags:
- JavaScript
- Node.js
- Runtime
- Server-Side
website: https://nodejs.org/
---
