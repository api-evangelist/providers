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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gearsnakes Field Operations Agentic Access
  operation_count: 2
  slug: gearsnakes-field-ops-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://gearsnakes-field-ops-public.netlify.app
  baseurl_source: declared
  description: The Requests API from Gearsnakes Field Operations — 1 operation(s) for requests.
  name: Gearsnakes Field Operations Requests API
  slug: gearsnakes-field-ops-requests-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/gearsnakes-field-ops/agentic-access/gearsnakes-field-ops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gearsnakes-field-ops-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gearsnakes-field-ops/rules/gearsnakes-field-ops-rules.yml
  title: ''
  type: Spectral
  url: rules/gearsnakes-field-ops-rules.yml
- group: agent
  href: https://artifacts.apis.io/gearsnakes-field-ops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gearsnakes-field-ops/conventions/gearsnakes-field-ops-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gearsnakes-field-ops-conventions.yml
- group: design
  href: https://artifacts.apis.io/gearsnakes-field-ops/conventions/gearsnakes-field-ops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gearsnakes-field-ops-conventions.yml
- group: design
  href: https://artifacts.apis.io/gearsnakes-field-ops/errors/gearsnakes-field-ops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gearsnakes-field-ops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gearsnakes-field-ops/conformance/gearsnakes-field-ops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gearsnakes-field-ops-conformance.yml
- group: other
  href: https://artifacts.apis.io/gearsnakes-field-ops/hosts/gearsnakes-field-ops-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gearsnakes-field-ops-hosts.yml
- group: other
  href: https://artifacts.apis.io/gearsnakes-field-ops/vendors/gearsnakes-field-ops-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gearsnakes-field-ops-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gearsnakes-field-ops/security/gearsnakes-field-ops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gearsnakes-field-ops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gearsnakes-field-ops-public.netlify.app
- group: docs
  title: ''
  type: APIReference
  url: https://gearsnakes-field-ops-public.netlify.app/openapi.json
created: '2026-11-17'
description: Gearsnakes Field Operations provides owner‑operated local courier pickup and delivery services across Norwalk, Los Angeles County, and Orange County. Each request is reviewed individually, quoted, and may include field verification, photo/video documentation, and authorized equipment transfer. The platform offers a review‑only API for submitting inquiries, with rate limits and Idempotency‑Key handling, but does not process payments or dispatch couriers directly.
layout: provider
modified: '2026-11-17'
name: Gearsnakes Field Operations
nav: Providers
network: true
overview: 'Gearsnakes Field Operations publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Requests API. Tagged areas include Couriers, Delivery, Field Verification, and Documentation.


  The Gearsnakes Field Operations catalog on APIs.io includes 1 Spectral governance ruleset.


  Gearsnakes Field Operations'' developer surface includes API reference and 11 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Gearsnakes Field Operations API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: gearsnakes-field-ops-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 43.3
    developer_ergonomics: 8.7
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gearsnakes-field-ops/gearsnakes-field-ops-2026-12-08T211508.png
security:
- kind: domain-security
  name: Gearsnakes Field Operations Domain Security
  slug: gearsnakes-field-ops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: gearsnakes-field-ops-check-and-submit-inquiry
  slug: gearsnakes-field-ops-check-and-submit-inquiry
  url: https://artifacts.apis.io/gearsnakes-field-ops/skills/gearsnakes-field-ops-check-and-submit-inquiry.md
slug: gearsnakes-field-ops
tags:
- Couriers
- Delivery
- Field Verification
- Documentation
website: https://gearsnakes-field-ops-public.netlify.app
---
