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
- description: Massdriver is an internal developer platform providing self-service infrastructure, ephemeral environments, and cloud operations for engineering teams.
  name: Massdriver
  slug: massdriver
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/massdriver/plans/massdriver-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/massdriver-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/massdriver/rate-limits/massdriver-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/massdriver-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/massdriver/finops/massdriver-finops.yml
  title: ''
  type: FinOps
  url: finops/massdriver-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.massdriver.cloud/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.massdriver.cloud/rss.xml
- group: auth
  href: https://artifacts.apis.io/massdriver/security/massdriver-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/massdriver-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/massdriver/security/massdriver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/massdriver-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/massdriver
- group: company
  title: ''
  type: Website
  url: https://www.massdriver.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.massdriver.cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/massdriver-cloud
- group: build
  title: ''
  type: Integrations
  url: https://www.massdriver.cloud/partners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/massdriver-cloud/claude-plugins
created: '2026-03-27'
description: Massdriver is an internal developer platform providing self-service infrastructure, ephemeral environments, and cloud operations for engineering teams.
finops:
- has_sources: false
  method: generated
  name: Massdriver Finops
  primary_unit: request
  service_category: API
  slug: massdriver-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/massdriver.png
layout: provider
modified: '2026-10-06'
name: Massdriver
nav: Providers
network: true
overview: 'Massdriver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Infrastructure, Developer Experience, and Internal Developer Platform.


  Massdriver''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Massdriver Plans Pricing
  plan_count: 3
  slug: massdriver-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Massdriver Rate Limits
  slug: massdriver-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 46.4
    operational_transparency: 21.4
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/massdriver/massdriver-2026-06-20T185017.png
security:
- kind: domain-security
  name: Massdriver Domain Security
  slug: massdriver-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Massdriver Vulnerability Disclosure
  slug: massdriver-vulnerability-disclosure
  summary_line: no policy recorded
slug: massdriver
tags:
- Cloud Infrastructure
- Developer Experience
- Internal Developer Platform
website: https://www.massdriver.cloud
---
