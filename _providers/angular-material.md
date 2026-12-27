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
api_count: 2
apis:
- description: Angular Material is a comprehensive UI component library implementing Material Design for Angular applications. Since Angular 18, Angular Material fully supports Material Design 3 (M3) with design tok
  name: Angular Material Components API
  slug: angular-material-components-api
- description: The Angular Component Dev Kit (CDK) provides behavior primitives for building custom accessible UI components without Material Design styling. Includes overlay positioning, drag-and-drop, virtual scro
  name: Angular CDK API
  slug: angular-cdk-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/angular-material/plans/angular-material-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angular-material-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/angular-material/rate-limits/angular-material-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angular-material-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/angular-material/finops/angular-material-finops.yml
  title: ''
  type: FinOps
  url: finops/angular-material-finops.yml
- group: auth
  href: https://artifacts.apis.io/angular-material/security/angular-material-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angular-material-domain-security.yml
- group: company
  title: Angular Material Website
  type: Website
  url: https://material.angular.dev/
- group: build
  title: Angular Components GitHub Repository
  type: GitHub
  url: https://github.com/angular/components
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://github.com/angular/components/blob/main/CHANGELOG.md
- group: company
  title: Angular Blog
  type: Blog
  url: https://blog.angular.dev/
- group: start
  title: Getting Started Guide
  type: GettingStarted
  url: https://material.angular.dev/guide/getting-started
- group: docs
  title: Theming Guide
  type: Guide
  url: https://material.angular.dev/guide/theming
- group: other
  title: Accessibility Guide
  type: Accessibility
  url: https://material.angular.dev/guide/accessibility
- group: start
  title: Angular Material on npm
  type: PackageRegistry
  url: https://www.npmjs.com/package/@angular/material
- group: start
  title: Angular CDK on npm
  type: PackageRegistry
  url: https://www.npmjs.com/package/@angular/cdk
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/angular/components/blob/main/LICENSE
- group: other
  title: Contributing Guide
  type: Contributing
  url: https://github.com/angular/components/blob/main/CONTRIBUTING.md
- group: operate
  title: Stack Overflow Angular Material Tag
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/angular-material
- group: operate
  title: Angular Discord
  type: Discord
  url: https://discord.gg/angular
- group: other
  title: Angular on Twitter
  type: X
  url: https://twitter.com/angular
- group: agent
  title: ''
  type: LlmsText
  url: https://angular.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/angular-material/terms/angular-material-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/angular-material-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/angular-material/data-license/angular-material-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angular-material-data-license.yml
created: '2024-01-01'
description: Angular Material is the official Material Design component library for Angular applications, maintained by the Angular team at Google. It provides over 30 accessible UI components implementing Material Design 3 (M3) with design tokens, a theming system based on CSS custom properties, and the Angular Component Dev Kit (CDK) with behavior primitives for custom component development. Angular Material is published on npm as @angular/material and @angular/cdk.
finops:
- has_sources: false
  method: generated
  name: Angular Material Finops
  primary_unit: request
  service_category: API
  slug: angular-material-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/angular-material.png
layout: provider
modified: '2026-04-19'
name: Angular Material
nav: Providers
network: true
overview: 'Angular Material is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility, Angular, Frontend, Material Design, and Material Design 3.


  Angular Material''s developer surface includes GitHub presence, changelog, engineering blog, getting-started guide, Stack Overflow tag, and 16 more developer resources.'
plans:
- name: Angular Material Plans Pricing
  plan_count: 3
  slug: angular-material-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Angular Material Rate Limits
  slug: angular-material-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 26.2
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angular-material/angular-material-2026-06-20T171958.png
security:
- kind: domain-security
  name: Angular Material Domain Security
  slug: angular-material-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: angular-material
tags:
- Accessibility
- Angular
- Frontend
- Material Design
- Material Design 3
- Open Source
- TypeScript
- UI Components
website: https://material.angular.dev/
---
