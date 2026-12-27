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
- description: Pabbly Connect is a workflow automation platform for connecting cloud applications and automating business processes.
  name: Pabbly Connect
  slug: pabbly-connect
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/pabbly-connect/plans/pabbly-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pabbly-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pabbly-connect/rate-limits/pabbly-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pabbly-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pabbly-connect/finops/pabbly-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/pabbly-connect-finops.yml
- group: auth
  href: https://artifacts.apis.io/pabbly-connect/security/pabbly-connect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pabbly-connect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pabbly-connect/security/pabbly-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pabbly-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pabbly-connect/security/pabbly-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pabbly-connect-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pabbly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pabbly-connect
- group: company
  title: ''
  type: Website
  url: https://www.pabbly.com/connect/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pabbly.com/connect/integrations/
- group: build
  title: ''
  type: Integrations
  url: https://www.pabbly.com/marketplace/
- group: company
  title: ''
  type: Blog
  url: https://www.pabbly.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/pabbly-connect/compliance/pabbly-connect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pabbly-connect-compliance.yml
created: 2026-03-27
description: Pabbly Connect is a workflow automation platform for connecting cloud applications and automating business processes.
finops:
- has_sources: false
  method: generated
  name: Pabbly Connect Finops
  primary_unit: request
  service_category: API
  slug: pabbly-connect-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pabbly-connect.png
layout: provider
modified: '2026-04-28'
name: Pabbly Connect
nav: Providers
network: true
overview: 'Pabbly Connect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include No-Code and Workflow Automation.


  Pabbly Connect''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Pabbly Connect Plans Pricing
  plan_count: 3
  slug: pabbly-connect-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Pabbly Connect Rate Limits
  slug: pabbly-connect-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 13.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 21.4
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pabbly-connect/pabbly-connect-2026-06-20T191305.png
security:
- kind: domain-security
  name: Pabbly Connect Domain Security
  slug: pabbly-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pabbly Connect Vulnerability Disclosure
  slug: pabbly-connect-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pabbly Connect Trust Center
  slug: pabbly-connect-trust-center
  summary_line: SOC 2, ISO 27001
slug: pabbly-connect
tags:
- No-Code
- Workflow Automation
website: https://www.pabbly.com/connect/
---
