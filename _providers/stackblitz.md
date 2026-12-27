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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A lightweight (3kB gzipped) JavaScript SDK that lets developers programmatically create, open, and embed StackBlitz projects in web pages, documentation sites, or blog posts. Provides six primary meth
  name: StackBlitz JavaScript SDK
  slug: javascript-sdk
- description: A browser-based runtime API that executes Node.js applications and operating system commands directly inside a browser tab using WebAssembly. Provides classes and methods for booting a container insta
  name: WebContainer API
  slug: webcontainer-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/stackblitz/security/stackblitz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackblitz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackblitz.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stackblitz.com
- group: docs
  title: ''
  type: WebContainersDocumentation
  url: https://webcontainers.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackblitz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackblitz
- group: company
  title: ''
  type: Blog
  url: https://blog.stackblitz.com
- group: commercial
  title: ''
  type: Pricing
  url: https://stackblitz.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stackblitz.com
- group: other
  title: ''
  type: X
  url: https://x.com/stackblitz
- group: commercial
  href: https://artifacts.apis.io/stackblitz/plans/stackblitz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackblitz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stackblitz/rate-limits/stackblitz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackblitz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackblitz/finops/stackblitz-finops.yml
  title: ''
  type: FinOps
  url: finops/stackblitz-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackblitz/bolt-slides
created: '2026-06-12'
description: StackBlitz is an online development environment that runs Node.js applications entirely in the browser using WebContainers, a WebAssembly-based operating system that boots Node.js in milliseconds without a remote server. It serves developers, technical writers, and platform teams who need interactive coding environments, documentation playgrounds, or embedded IDE experiences. The platform provides a JavaScript SDK for programmatically creating and embedding projects, and a WebContainer API for booting full Node.js runtimes directly inside web applications. StackBlitz also offers Codeflow, a one-click GitHub integration for pull request review and issue fixing workflows.
finops:
- has_sources: true
  method: generated
  name: StackBlitz Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: stackblitz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackblitz.png
jsonld:
- class_count: 0
  name: Stackblitz Context
  property_count: 32
  slug: stackblitz-context
layout: provider
modified: '2026-06-12'
name: StackBlitz
nav: Providers
network: true
overview: 'StackBlitz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, WebAssembly, Node.js, IDE, and Browser Runtime.


  The StackBlitz catalog on APIs.io includes 1 JSON-LD context.


  StackBlitz''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: StackBlitz Plans Pricing
  plan_count: 4
  slug: stackblitz-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: StackBlitz Rate Limits
  slug: stackblitz-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 29.5
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 19.6
  provenance: null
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
screenshot: https://apis.io/screenshots/stackblitz/stackblitz-2026-06-20T194443.png
security:
- kind: domain-security
  name: StackBlitz Domain Security
  slug: stackblitz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackblitz
tags:
- Developer Tools
- WebAssembly
- Node.js
- IDE
- Browser Runtime
- Code Environments
website: https://stackblitz.com
---
