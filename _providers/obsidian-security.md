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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Obsidian Security is a SaaS security platform providing threat detection, posture management, and compliance monitoring for cloud applications.
  name: Obsidian Security
  slug: obsidian-security
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/obsidian-security/plans/obsidian-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obsidian-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/obsidian-security/rate-limits/obsidian-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/obsidian-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/obsidian-security/finops/obsidian-security-finops.yml
  title: ''
  type: FinOps
  url: finops/obsidian-security-finops.yml
- group: auth
  href: https://artifacts.apis.io/obsidian-security/security/obsidian-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/obsidian-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/obsidian-security/security/obsidian-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obsidian-security-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/obsidian-security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/obsidiansecurity
- group: company
  title: ''
  type: Website
  url: https://www.obsidiansecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.obsidiansecurity.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.obsidiansecurity.com/blog
created: '2026-03-27'
description: Obsidian Security is a SaaS security platform providing threat detection, posture management, and compliance monitoring for cloud applications.
finops:
- has_sources: false
  method: generated
  name: Obsidian Security Finops
  primary_unit: request
  service_category: API
  slug: obsidian-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/obsidian-security.png
layout: provider
modified: '2026-04-28'
name: Obsidian Security
nav: Providers
network: true
overview: 'Obsidian Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Security and Threat Detection.


  Obsidian Security''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Obsidian Security Plans Pricing
  plan_count: 3
  slug: obsidian-security-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Obsidian Security Rate Limits
  slug: obsidian-security-rate-limits
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/obsidian-security/obsidian-security-2026-06-20T190555.png
security:
- kind: domain-security
  name: Obsidian Security Domain Security
  slug: obsidian-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Obsidian Security Trust Center
  slug: obsidian-security-trust-center
  summary_line: SOC 2, ISO 27001
slug: obsidian-security
tags:
- SaaS Security
- Threat Detection
website: https://www.obsidiansecurity.com
---
