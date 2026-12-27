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
- description: OwnBackup (Own Company) is a SaaS data protection platform providing backup, recovery, and sandbox seeding for Salesforce and other cloud applications.
  name: OwnBackup
  slug: ownbackup
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ownbackup/plans/ownbackup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ownbackup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ownbackup/rate-limits/ownbackup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ownbackup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ownbackup/finops/ownbackup-finops.yml
  title: ''
  type: FinOps
  url: finops/ownbackup-finops.yml
- group: auth
  href: https://artifacts.apis.io/ownbackup/security/ownbackup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ownbackup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ownbackup/security/ownbackup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownbackup-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ownbackup
- group: company
  title: ''
  type: Website
  url: https://www.owndata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.owndata.com/resources
- group: other
  href: https://artifacts.apis.io/ownbackup/compliance/ownbackup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ownbackup-compliance.yml
created: '2026-03-27'
description: OwnBackup (Own Company) is a SaaS data protection platform providing backup, recovery, and sandbox seeding for Salesforce and other cloud applications.
finops:
- has_sources: false
  method: generated
  name: OwnBackup Finops
  primary_unit: request
  service_category: API
  slug: ownbackup-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ownbackup.png
layout: provider
modified: '2026-04-28'
name: OwnBackup
nav: Providers
network: true
overview: 'OwnBackup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Protection and SaaS Backup.


  OwnBackup''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: OwnBackup Plans Pricing
  plan_count: 3
  slug: ownbackup-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: OwnBackup Rate Limits
  slug: ownbackup-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 10.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.05
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 7.1
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ownbackup/ownbackup-2026-06-20T191251.png
security:
- kind: domain-security
  name: OwnBackup Domain Security
  slug: ownbackup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OwnBackup Trust Center
  slug: ownbackup-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: ownbackup
tags:
- Data Protection
- SaaS Backup
website: https://www.owndata.com
---
