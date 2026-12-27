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
    cli: quarter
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Docusaurus is an open-source static site generator for documentation sites with React, MDX, versioning, i18n, and a plugin architecture. Docusaurus does not expose an HTTP API; it is a build tool cons
  name: Docusaurus
  slug: docusaurus
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/docusaurus/plans/docusaurus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docusaurus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docusaurus/rate-limits/docusaurus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docusaurus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docusaurus/finops/docusaurus-finops.yml
  title: ''
  type: FinOps
  url: finops/docusaurus-finops.yml
- group: other
  href: https://artifacts.apis.io/docusaurus/vendor-facets/docusaurus-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/docusaurus-vendor-facets.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/facebook/docusaurus/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/facebook/docusaurus/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/facebook/docusaurus/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/facebook/docusaurus/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/facebook/docusaurus/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/docusaurus/security/docusaurus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docusaurus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docusaurus.io
- group: docs
  title: ''
  type: Documentation
  url: https://docusaurus.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook/docusaurus
- group: company
  title: ''
  type: Blog
  url: https://docusaurus.io/blog
- group: operate
  title: ''
  type: Community
  url: https://docusaurus.io/community/support
- group: other
  title: ''
  type: Showcase
  url: https://docusaurus.io/showcase
- group: commercial
  href: https://artifacts.apis.io/docusaurus/data-license/docusaurus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docusaurus-data-license.yml
created: '2026-03-16'
description: Docusaurus is an open-source static site generator built by Meta for creating documentation websites. Powered by React, it supports MDX, versioning, internationalization, search, and a plugin ecosystem, making it a popular choice for open-source project documentation and developer portals.
finops:
- has_sources: false
  method: generated
  name: Docusaurus Finops
  primary_unit: request
  service_category: API
  slug: docusaurus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docusaurus.png
layout: provider
modified: '2026-04-28'
name: Docusaurus
nav: Providers
network: true
overview: 'Docusaurus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Documentation, Open Source, React, Static Site Generator, and Developer Portal.


  Docusaurus'' developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Docusaurus Plans Pricing
  plan_count: 3
  slug: docusaurus-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Docusaurus Rate Limits
  slug: docusaurus-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 4.67
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 20.8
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
screenshot: https://apis.io/screenshots/docusaurus/docusaurus-2026-06-20T180120.png
security:
- kind: domain-security
  name: Docusaurus Domain Security
  slug: docusaurus-domain-security
  summary_line: TLSv1.3
slug: docusaurus
tags:
- Documentation
- Open Source
- React
- Static Site Generator
- Developer Portal
website: https://docusaurus.io
---
