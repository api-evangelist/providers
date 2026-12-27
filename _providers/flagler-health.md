---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flagler Health provides an AI‑native operating system for musculoskeletal care.
  name: Flagler Health API
  slug: flagler-health-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flagler-health/well-known/flagler-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flagler-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/flagler-health/hosts/flagler-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flagler-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/flagler-health/vendors/flagler-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flagler-health-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flaglerhealth.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flaglerhealth.io/
- group: auth
  href: https://artifacts.apis.io/flagler-health/security/flagler-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flagler-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flaglerhealth.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.flaglerhealth.io/mcp
  - status: 403
    url: https://api.flaglerhealth.io/graphql
  - status: 403
    url: https://api.flaglerhealth.io/mcp
  - status: 200
    url: https://www.flaglerhealth.io/
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Flagler Health is the AI‑native operating system for musculoskeletal (MSK) care. It seamlessly coordinates clinical and administrative workflows across the full patient lifecycle inside providers' existing EMRs, delivering a modular platform that scales efficiently for healthcare organizations. Flagler combines software, operational expertise, and financial infrastructure to help practices grow without adding complexity for clinicians or staff.
image: https://cdn.sanity.io/images/yv3fdy5e/production/5d274b71d8b37060a111de9aab7a21ee26818e88-2400x1260.png?w=1200&h=630&fit=crop&auto=format
layout: provider
modified: '2026-12-16'
name: Flagler Health
nav: Providers
network: true
overview: 'Flagler Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Musculoskeletal, AI Platform, Revenue Cycle Management, Patient Engagement, and EMR Integration.


  Flagler Health''s developer surface includes documentation and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flagler Health Domain Security
  slug: flagler-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flagler-health
tags:
- Musculoskeletal
- AI Platform
- Revenue Cycle Management
- Patient Engagement
- EMR Integration
website: https://www.flaglerhealth.io/
---
