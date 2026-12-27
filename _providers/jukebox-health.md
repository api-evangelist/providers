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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/jukebox-health/vendors/jukebox-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jukebox-health-vendors.yml
- group: agent
  href: https://artifacts.apis.io/jukebox-health/well-known/jukebox-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jukebox-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/jukebox-health/hosts/jukebox-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jukebox-health-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.jukeboxhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jukeboxhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jukeboxhealth.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/jukebox-health/security/jukebox-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jukebox-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jukeboxhealth.com/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.jukeboxhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jukebox Health provides home modification and occupational therapy services aimed at preserving independence for members of health plans. Their platform combines predictive analytics, clinical data, and a vetted contractor network to assess homes, identify safety risks, and implement modifications such as ramps, grab bars, and accessibility upgrades. By integrating functional, environmental, and clinical insights, they help Medicaid and value‑based care programs reduce falls, hospitalizations, and institutional placements while supporting member dignity and cost‑effective care.
image: https://jukeboxhealth.comhttps//storage.googleapis.com/jukebox-www-public/media/home-diorama-1200x630.png
layout: provider
modified: '2026-12-04'
name: Jukebox Health
nav: Providers
network: true
overview: Jukebox Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Home Modification, Occupational Therapy, Medicaid, and Value-Based Care.
random_paper: 35
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jukebox-health/jukebox-health-2026-12-08T222057.png
security:
- kind: domain-security
  name: Jukebox Health Domain Security
  slug: jukebox-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jukebox-health
tags:
- Healthcare
- Home Modification
- Occupational Therapy
- Medicaid
- Value-Based Care
website: https://www.jukeboxhealth.com/
---
