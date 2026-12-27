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
- description: The Invicti API provides programmatic access to Invicti security scanning capabilities, including API Discovery which helps build a complete inventory of an organization's internal and external API as
  name: Invicti API
  slug: invicti-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/invicti/plans/invicti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invicti-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/invicti/rate-limits/invicti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invicti-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invicti/finops/invicti-finops.yml
  title: ''
  type: FinOps
  url: finops/invicti-finops.yml
- group: auth
  href: https://artifacts.apis.io/invicti/security/invicti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invicti-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invicti/security/invicti-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invicti-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invicti/security/invicti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invicti-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.invicti.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Invicti-Security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/invicti-security
- group: company
  title: ''
  type: Website
  url: https://www.invicti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.invicti.com/support/
- group: operate
  title: ''
  type: Support
  url: https://www.invicti.com/support/
- group: other
  href: https://artifacts.apis.io/invicti/compliance/invicti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/invicti-compliance.yml
created: '2025-01-08'
description: Invicti is an enterprise web application security solution providing automated vulnerability scanning, DAST, and API security testing. The Invicti platform includes API Discovery capabilities that help build a complete inventory of an organization's internal and external API assets.
finops:
- has_sources: false
  method: generated
  name: Invicti Finops
  primary_unit: request
  service_category: API
  slug: invicti-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/invicti.png
layout: provider
modified: '2026-04-28'
name: Invicti
nav: Providers
network: true
overview: 'Invicti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Security, DAST, Security, and Vulnerability Scanning.


  Invicti''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
plans:
- name: Invicti Plans Pricing
  plan_count: 3
  slug: invicti-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Invicti Rate Limits
  slug: invicti-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 16.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invicti/invicti-2026-06-20T183522.png
security:
- kind: domain-security
  name: Invicti Domain Security
  slug: invicti-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Invicti Vulnerability Disclosure
  slug: invicti-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Invicti Trust Center
  slug: invicti-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: invicti
tags:
- API Security
- DAST
- Security
- Vulnerability Scanning
website: https://www.invicti.com/
---
