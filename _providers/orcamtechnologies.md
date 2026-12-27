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
- group: operate
  href: https://artifacts.apis.io/orcamtechnologies/changelog/orcamtechnologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orcamtechnologies-changelog.yml
- group: other
  href: https://artifacts.apis.io/orcamtechnologies/hosts/orcamtechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orcamtechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/orcamtechnologies/vendors/orcamtechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orcamtechnologies-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orcam.com/en-us/terms-of-use
- group: other
  title: ''
  type: Leadership
  url: https://www.orcam.com/en-us/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.orcam.com/en-us/release-notes
- group: auth
  href: https://artifacts.apis.io/orcamtechnologies/security/orcamtechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orcamtechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orcam.com
coverage:
  checked: '2026-12-17'
  detail: OrCam Technologies offers assistive hardware devices and does not provide a public developer API.
  evidence:
  - status: 200
    url: https://orcam.com
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: OrCam Technologies develops AI-powered assistive devices that empower people with visual impairments to read text, recognize faces, and interact with their environment. Their product line includes wearable smart cameras and handheld magnifiers that provide real‑time audio descriptions, enabling greater independence for low‑vision and blind users. The company emphasizes continuous software updates via the OrCam app for Android and iOS, ensuring devices stay current with the latest AI capabilities.
layout: provider
modified: '2026-12-17'
name: OrCam Technologies
nav: Providers
network: true
overview: 'OrCam Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Assistive Technology, Artificial Intelligence, Vision Impairment, and Wearable Devices.


  OrCam Technologies'' developer surface includes changelog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 6.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OrCam Technologies Domain Security
  slug: orcamtechnologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orcamtechnologies
tags:
- Company
- Assistive Technology
- Artificial Intelligence
- Vision Impairment
- Wearable Devices
website: https://orcam.com
---
