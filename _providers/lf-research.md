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
- description: Programmatic access to LF Research publications, open source trend data, and industry analysis resources.
  name: LF Research API
  slug: lf-research-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lf-research/plans/lf-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-research-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-research/rate-limits/lf-research-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-research-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-research/finops/lf-research-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-research-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.linuxfoundation.org/
- group: auth
  href: https://artifacts.apis.io/lf-research/security/lf-research-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lf-research-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lf-research/security/lf-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-research-domain-security.yml
- group: docs
  title: LF Research Documentation
  type: Documentation
  url: https://www.linuxfoundation.org/research
- group: build
  title: LF Research GitHub
  type: GitHubOrg
  url: https://github.com/LF-Engineering
- group: other
  title: LF Research Publications
  type: Publications
  url: https://www.linuxfoundation.org/research
- group: operate
  title: LF Research Contact
  type: Contact
  url: mailto:research@linuxfoundation.org
- group: company
  title: ''
  type: Blog
  url: https://www.linuxfoundation.org/blog/rss.xml
created: '2026-03-16'
description: LF Research is the Linux Foundation's research arm that publishes reports and studies on open source trends, OSPO practices, technology adoption, and industry analysis. It provides data-driven insights to help organizations understand and participate in open source ecosystems.
finops:
- has_sources: false
  method: generated
  name: LF Research Finops
  primary_unit: request
  service_category: API
  slug: lf-research-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-research.png
layout: provider
modified: '2026-04-28'
name: LF Research
nav: Providers
network: true
overview: 'LF Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analysis, Linux Foundation, Open Source, and Research.


  LF Research''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: LF Research Plans Pricing
  plan_count: 3
  slug: lf-research-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: LF Research Rate Limits
  slug: lf-research-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/lf-research/lf-research-2026-06-20T184453.png
security:
- kind: domain-security
  name: LF Research Domain Security
  slug: lf-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LF Research Vulnerability Disclosure
  slug: lf-research-vulnerability-disclosure
  summary_line: no policy recorded
slug: lf-research
tags:
- Analysis
- Linux Foundation
- Open Source
- Research
website: https://www.linuxfoundation.org/
---
