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
api_count: 4
apis:
- description: REST API for Blackboard Learn, the flagship LMS. Covers users, courses, content, grades, assignments, announcements, terms, system roles, and SIS data integration. SOAP APIs are also available for leg
  name: Blackboard Learn REST API
  slug: learn-rest
- description: REST API for Anthology Ally, the accessibility and learning effectiveness service.
  name: Anthology Ally REST API
  slug: ally-rest
- description: REST API for Anthology Student, the SIS for higher education.
  name: Anthology Student REST API
  slug: student-rest
- description: Legacy SOAP web services for Blackboard Learn integrations.
  name: Blackboard Learn SOAP API (Legacy)
  slug: learn-soap
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/blackboard/security/blackboard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blackboard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blackboard/security/blackboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackboard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackboard/security/blackboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackboard-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackboard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blackboardlearn
- group: company
  title: ''
  type: Website
  url: https://www.anthology.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.blackboard.com/
- group: commercial
  href: https://artifacts.apis.io/blackboard/plans/blackboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blackboard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blackboard/rate-limits/blackboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blackboard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blackboard/finops/blackboard-finops.yml
  title: ''
  type: FinOps
  url: finops/blackboard-finops.yml
created: '2026-05-08'
description: Blackboard (now part of Anthology) provides Blackboard Learn LMS plus the Anthology product suite (Ally, Student). The Anthology Developer portal exposes REST APIs for Learn, Ally, and Student, with versions across the 3200, 3900, and 4000 series and ongoing backward compatibility.
finops:
- has_sources: true
  method: generated
  name: Blackboard Finops
  primary_unit: ''
  service_category: Education & Training
  slug: blackboard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blackboard.png
layout: provider
modified: '2026-05-08'
name: Blackboard
nav: Providers
network: true
overview: Blackboard is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech and LMS.
plans:
- name: Blackboard Plans Pricing
  plan_count: 1
  slug: blackboard-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Blackboard Rate Limits
  slug: blackboard-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 18.4
      score: 20.2
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 19.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackboard/blackboard-2026-06-20T173333.png
security:
- kind: domain-security
  name: Blackboard Domain Security
  slug: blackboard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blackboard Vulnerability Disclosure
  slug: blackboard-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Blackboard Trust Center
  slug: blackboard-trust-center
  summary_line: ISO 27001, FedRAMP
slug: blackboard
tags:
- EdTech
- LMS
website: https://www.anthology.com/
---
