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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/janus-health/well-known/janus-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/janus-health-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.janus-ai.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.janus-ai.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.janus-ai.com/about/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.janus-ai.com/blog/category/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.janus-ai.com/
- group: other
  href: https://artifacts.apis.io/janus-health/hosts/janus-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/janus-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/janus-health/vendors/janus-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/janus-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/janus-health/security/janus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janus-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.janus-ai.com
coverage:
  checked: '2026-12-23'
  detail: OpenAPI endpoints returned HTML pages instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.janus-ai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Janus Health delivers AI‑powered solutions for revenue‑cycle management, automating billing, claims processing, and patient financial interactions. Their platform leverages machine learning to predict payment outcomes, streamline prior authorizations, and provide actionable insights for healthcare providers, insurers, and patients, improving cash flow and reducing administrative overhead across the health‑care ecosystem.
image: https://www.janus-ai.com/wp-content/uploads/2025/03/Video-Overlay-Image-1024x669.png
layout: provider
modified: '2026-12-04'
name: Janus Health
nav: Providers
network: true
overview: 'Janus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Revenue Cycle Management, Automation, and Health Tech.


  Janus Health''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/janus-health/janus-health-2026-12-08T221609.png
security:
- kind: domain-security
  name: Janus Health Domain Security
  slug: janus-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: janus-health
tags:
- Healthcare
- Artificial Intelligence
- Revenue Cycle Management
- Automation
- Health Tech
- Company
website: https://www.janus-ai.com
---
