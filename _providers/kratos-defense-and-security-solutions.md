---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The Kratos Defense & Security Solutions API provides access to platform services and data for enterprise integration and automation.
  name: Kratos Defense & Security Solutions API
  slug: kratos-defense-and-security-solutions-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/llms/kratos-defense-and-security-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kratos-defense-and-security-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/hosts/kratos-defense-and-security-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kratos-defense-and-security-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/vendors/kratos-defense-and-security-solutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kratos-defense-and-security-solutions-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.kratosdefense.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kratosdefense.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.kratosdefense.com/about/leadership
- group: commercial
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/plans/kratos-defense-and-security-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kratos-defense-and-security-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/rate-limits/kratos-defense-and-security-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kratos-defense-and-security-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/finops/kratos-defense-and-security-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/kratos-defense-and-security-solutions-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kratosdefense.com/newsroom
- group: auth
  href: https://artifacts.apis.io/kratos-defense-and-security-solutions/security/kratos-defense-and-security-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kratos-defense-and-security-solutions-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kratos-defense-and-security-solutions
- group: company
  title: ''
  type: Website
  url: https://www.kratosdefense.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kratosdefense.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kratosdefense.com/terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kratosdefense.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.kratosdefense.com
created: '2026-04-19'
description: Kratos Defense & Security Solutions is a leading U.S. defense and security contractor delivering advanced aerospace, missile, unmanned systems, and cyber capabilities. Its API offers programmatic access to a broad portfolio of data, platform services, and integration points for enterprise customers, partners, and government agencies, supporting mission‑critical operations across air, space, and ground domains.
finops:
- has_sources: true
  method: generated
  name: Kratos Defense & Security Solutions Finops
  primary_unit: ''
  service_category: Defense Technology
  slug: kratos-defense-and-security-solutions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kratos-defense-and-security-solutions.png
layout: provider
modified: '2026-10-06'
name: Kratos Defense & Security Solutions
nav: Providers
network: true
overview: 'Kratos Defense & Security Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Security, Unmanned Systems, Aerospace, and Missile.


  Kratos Defense & Security Solutions'' developer surface includes support, engineering blog, documentation, API reference, and 13 more developer resources.'
plans:
- name: Kratos Defense & Security Solutions Plans Pricing
  plan_count: 1
  slug: kratos-defense-and-security-solutions-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Kratos Defense & Security Solutions Rate Limits
  slug: kratos-defense-and-security-solutions-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.1
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 4.8
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kratos-defense-and-security-solutions/kratos-defense-and-security-solutions-2026-06-20T184152.png
security:
- kind: domain-security
  name: Kratos Defense & Security Solutions Domain Security
  slug: kratos-defense-and-security-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kratos-defense-and-security-solutions
tags:
- Defense
- Security
- Unmanned Systems
- Aerospace
- Missile
- Cyber
website: https://www.kratosdefense.com
---
