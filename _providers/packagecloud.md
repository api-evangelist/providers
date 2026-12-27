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
- description: REST API for automating common tasks for debian, rpm, rubygems, python, npm, maven, and helm packages. Supports repository management, package upload and deletion, access token management, GPG key man
  name: packagecloud REST API
  slug: packagecloud-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/packagecloud/security/packagecloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packagecloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packagecloud.io
- group: docs
  title: ''
  type: Documentation
  url: https://packagecloud.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/computology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/packagecloud
- group: company
  title: ''
  type: Blog
  url: https://blog.packagecloud.io
- group: commercial
  title: ''
  type: Pricing
  url: https://packagecloud.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.packagecloudstatus.io/
- group: other
  title: ''
  type: X
  url: https://x.com/packagecloudio
- group: commercial
  href: https://artifacts.apis.io/packagecloud/plans/packagecloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packagecloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/packagecloud/rate-limits/packagecloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packagecloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packagecloud/finops/packagecloud-finops.yml
  title: ''
  type: FinOps
  url: finops/packagecloud-finops.yml
created: 2026-06-13
description: packagecloud is a hosted private package repository service with a REST API for managing repositories, uploading and distributing packages across formats including deb, rpm, gem, npm, maven, python, and helm charts. The API enables automation of package lifecycle management, access control via tokens, GPG key management, download statistics, and package promotion across repositories.
finops:
- has_sources: false
  method: generated
  name: packagecloud Finops
  primary_unit: ''
  service_category: ''
  slug: packagecloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packagecloud.png
jsonld:
- class_count: 10
  name: Packagecloud Context
  property_count: 16
  slug: packagecloud-context
layout: provider
modified: '2026-06-13'
name: packagecloud
nav: Providers
network: true
overview: 'packagecloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Package Management, Repository Hosting, DevOps, Debian, and RPM.


  The packagecloud catalog on APIs.io includes 1 JSON-LD context.


  packagecloud''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: packagecloud Plans Pricing
  plan_count: 4
  slug: packagecloud-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: packagecloud Rate Limits
  slug: packagecloud-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/packagecloud/packagecloud-2026-06-20T191309.png
security:
- kind: domain-security
  name: packagecloud Domain Security
  slug: packagecloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packagecloud
tags:
- Package Management
- Repository Hosting
- DevOps
- Debian
- RPM
- RubyGems
- npm
- Maven
- Helm
- CI/CD
- Developer Tools
website: https://packagecloud.io
---
