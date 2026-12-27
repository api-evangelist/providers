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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/atlas-health/hosts/atlas-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlas-health/vendors/atlas-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlas-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atlas-health/security/atlas-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlas.health
- group: docs
  title: ''
  type: Documentation
  url: https://atlas.health/resources
- group: company
  title: ''
  type: Blog
  url: https://atlas.health/blog
- group: operate
  title: ''
  type: Support
  url: https://atlas.health/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlas.health/privacy
- group: other
  href: https://artifacts.apis.io/atlas-health/privacy/atlas-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlas-health-privacy-policy.yml
created: '2026-10-22'
description: Atlas Health provides an AI‑powered platform that helps patients and health systems secure financial assistance for medical care. By matching patients to over 7,000 funding sources and automating eligibility, enrollment and claim workflows, Atlas improves access, reduces uncompensated care, and boosts revenue for providers. The service combines advanced AI with expert advocates to simplify complex financing, supporting hospitals, clinics and patients across the United States.
image: https://cdn.prod.website-files.com/699fa348f09b2eb3496fc045/699fa571903821e0afd80084_e68ec2f6a1e69c2ebdfbeeb2d00d6847_Atlas_openGraph_thumb.png
layout: provider
modified: '2026-10-22'
name: Atlas
nav: Providers
network: true
overview: 'Atlas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Patient Financing, and Platform.


  Atlas'' developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-health/atlas-health-2026-11-03T121247.png
security:
- kind: domain-security
  name: Atlas Domain Security
  slug: atlas-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlas-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Patient Financing
- Platform
website: https://atlas.health
---
