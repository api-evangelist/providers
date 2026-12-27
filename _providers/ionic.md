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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ionic provides a platform and APIs for building and deploying modern mobile applications and micro frontend experiences with cross-platform support.
  name: Ionic API
  slug: ionic-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ionic/plans/ionic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ionic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ionic/rate-limits/ionic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ionic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ionic/finops/ionic-finops.yml
  title: ''
  type: FinOps
  url: finops/ionic-finops.yml
- group: auth
  href: https://artifacts.apis.io/ionic/security/ionic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ionic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ionic/security/ionic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ionic-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://ionic.io/blog/feed
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drifty-co-
- group: company
  title: ''
  type: Website
  url: https://ionic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ionic.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ionic-team
- group: operate
  title: ''
  type: Support
  url: https://ionic.io/support
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ionic-team/capacitor-skills
created: '2025-02-08'
description: Ionic is a platform for building and deploying modern mobile applications and micro frontend experiences. Ionic provides tools, guides, and APIs to help developers build and ship incredible apps faster, including cross-platform mobile development capabilities.
finops:
- has_sources: false
  method: generated
  name: Ionic Finops
  primary_unit: request
  service_category: API
  slug: ionic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ionic.png
layout: provider
modified: '2026-04-28'
name: Ionic
nav: Providers
network: true
overview: 'Ionic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Application, Cross-Platform, Frontend, and Mobile Development.


  Ionic''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
plans:
- name: Ionic Plans Pricing
  plan_count: 3
  slug: ionic-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Ionic Rate Limits
  slug: ionic-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ionic/ionic-2026-06-20T183530.png
security:
- kind: domain-security
  name: Ionic Domain Security
  slug: ionic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ionic Vulnerability Disclosure
  slug: ionic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ionic
tags:
- Application
- Cross-Platform
- Frontend
- Mobile Development
website: https://ionic.io/
---
