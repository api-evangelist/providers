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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vitals/security/vitals-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vitals-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vitals/well-known/vitals-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vitals-security.txt
- group: agent
  href: https://artifacts.apis.io/vitals/well-known/vitals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitals-well-known.yml
- group: other
  href: https://artifacts.apis.io/vitals/hosts/vitals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitals-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitals/vendors/vitals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vitals/security/vitals-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vitals-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vitals/security/vitals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitals.com/
created: '2026-12-24'
description: Vitals operates Vitals.com, a consumer healthcare site where patients find doctors, dentists and other providers, read and write patient reviews and ratings, and compare credentials, insurance and office locations. Third-party reporting describes Vitals as a healthcare transparency and consumer engagement platform, now part of the WebMD corporate family. The EquityZen secondary-market listing this record came from describes it as a consumer engagement platform connecting patients with doctors.
layout: provider
modified: '2026-12-24'
name: Vitals
nav: Providers
network: true
overview: Vitals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Doctor Reviews, Provider Directory, and Patient Engagement.
random_paper: 19
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitals Domain Security
  slug: vitals-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Vitals Vulnerability Disclosure
  slug: vitals-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: vitals
tags:
- Company
- Healthcare
- Doctor Reviews
- Provider Directory
- Patient Engagement
- Healthcare Transparency
website: https://www.vitals.com/
---
