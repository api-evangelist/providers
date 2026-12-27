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
- description: Keepit is a SaaS backup and recovery platform providing independent cloud-to-cloud data protection for Microsoft 365, Google Workspace, Salesforce, and other SaaS applications.
  name: Keepit
  slug: keepit
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/keepit/plans/keepit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keepit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keepit/rate-limits/keepit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keepit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keepit/finops/keepit-finops.yml
  title: ''
  type: FinOps
  url: finops/keepit-finops.yml
- group: auth
  href: https://artifacts.apis.io/keepit/security/keepit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keepit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keepit/security/keepit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepit-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keepit-official
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keepit-a-s
- group: company
  title: ''
  type: Website
  url: https://www.keepit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.keepit.com/resources
- group: build
  title: ''
  type: Integrations
  url: https://www.keepit.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.keepit.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.keepit.com/blog/
- group: other
  href: https://artifacts.apis.io/keepit/compliance/keepit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keepit-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keepit-official/keepit-skills
created: '2026-03-27'
description: Keepit is a SaaS backup and recovery platform providing independent cloud-to-cloud data protection for Microsoft 365, Google Workspace, Salesforce, and other SaaS applications.
finops:
- has_sources: false
  method: generated
  name: Keepit Finops
  primary_unit: request
  service_category: API
  slug: keepit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keepit.png
layout: provider
modified: '2026-04-28'
name: Keepit
nav: Providers
network: true
overview: 'Keepit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Protection, SaaS Backup, Backup and Recovery, and Cloud.


  Keepit''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Keepit Plans Pricing
  plan_count: 3
  slug: keepit-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Keepit Rate Limits
  slug: keepit-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 46.4
    operational_transparency: 11.9
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keepit/keepit-2026-06-20T183941.png
security:
- kind: domain-security
  name: Keepit Domain Security
  slug: keepit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Keepit Trust Center
  slug: keepit-trust-center
  summary_line: ISO 27001, GDPR
slug: keepit
tags:
- Data Protection
- SaaS Backup
- Backup and Recovery
- Cloud
website: https://www.keepit.com
---
