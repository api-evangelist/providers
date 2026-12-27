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
  href: https://artifacts.apis.io/woundzoom/hosts/woundzoom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/woundzoom-hosts.yml
- group: other
  href: https://artifacts.apis.io/woundzoom/vendors/woundzoom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/woundzoom-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/woundzoom
- group: auth
  href: https://artifacts.apis.io/woundzoom/security/woundzoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woundzoom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://woundzoom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://woundzoom.com/docs
- group: company
  title: ''
  type: Blog
  url: https://woundzoom.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://support.woundzoom.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://woundzoom.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://woundzoom.com/terms-of-use/
coverage:
  checked: '2026-11-15'
  detail: Developer portal redirects to Microsoft login, preventing unauthenticated access to API docs.
  evidence:
  - status: 302
    url: https://dev.woundzoom.com/
  reason: auth-required
  state: gated
created: '2026-11-15'
description: WoundZoom provides an AI-powered wound care platform that integrates imaging, measurement, documentation, and real-time analytics to help clinicians and healthcare leaders manage wound performance proactively. Founded in 2012, the solution connects data across acute care, long-term care, and home health settings, offering HL7/FHIR interoperability with major EHRs, SOC 2 Type 2 and HIPAA compliance, and tools for reducing assessment time and improving healing outcomes.
image: https://woundzoom.com/wp-content/uploads/cropped-WZ_logo-watermark-1.png
layout: provider
modified: '2026-11-15'
name: WoundZoom
nav: Providers
network: true
overview: 'WoundZoom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wound Care, Healthcare Software, Hospitals, Long-Term Care, and Home Care.


  WoundZoom''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WoundZoom Domain Security
  slug: woundzoom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: woundzoom
tags:
- Wound Care
- Healthcare Software
- Hospitals
- Long-Term Care
- Home Care
- EHR Integration
website: https://woundzoom.com/
---
