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
  href: https://artifacts.apis.io/bostonbiomotion/well-known/bostonbiomotion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bostonbiomotion-well-known.yml
- group: other
  href: https://artifacts.apis.io/bostonbiomotion/hosts/bostonbiomotion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bostonbiomotion-hosts.yml
- group: other
  href: https://artifacts.apis.io/bostonbiomotion/vendors/bostonbiomotion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bostonbiomotion-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://proteusmotion.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proteusmotion.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proteusmotion
- group: auth
  href: https://artifacts.apis.io/bostonbiomotion/security/bostonbiomotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bostonbiomotion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proteusmotion.com
- group: other
  href: https://artifacts.apis.io/bostonbiomotion/privacy/bostonbiomotion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bostonbiomotion-privacy-policy.yml
coverage:
  checked: '2026-10-03'
  detail: All attempted OpenAPI spec URLs on the API host returned 404, and no documentation host was identified.
  evidence:
  - status: 404
    url: https://api.proteusmotion.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Bostonbiomotion, now operating under the brand Proteus, provides advanced biomechanical measurement solutions for strength and power assessment. Their platform combines hardware sensors with cloud analytics to deliver real‑time performance insights for athletes, clinicians, and fitness facilities. The company focuses on sports performance, physical therapy, and training environments, offering products that capture motion data and translate it into actionable metrics for improving training outcomes.
image: https://proteusmotion.com/wp-content/uploads/2022/09/Moving-Proteus_wScreen-1024x576.webp
layout: provider
modified: '2026-10-03'
name: Bostonbiomotion
nav: Providers
network: true
overview: 'Bostonbiomotion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Bostonbiomotion''s developer surface includes support and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bostonbiomotion/bostonbiomotion-2026-11-03T122325.png
security:
- kind: domain-security
  name: Bostonbiomotion Domain Security
  slug: bostonbiomotion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bostonbiomotion
tags:
- Company
website: https://proteusmotion.com
---
