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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/xreal-technology/llms/xreal-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xreal-technology-llms.txt
- group: agent
  href: https://artifacts.apis.io/xreal-technology/well-known/xreal-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xreal-technology-well-known.yml
- group: other
  href: https://artifacts.apis.io/xreal-technology/hosts/xreal-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xreal-technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/xreal-technology/vendors/xreal-technology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xreal-technology-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xreal.com/au/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.xreal.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xreal.com/au/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nreal-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.xreal.com/release-notes/xreal-sdk-3-1-9-preview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.xreal.com/reference/nrsdk/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xreal.com/Getting Started with XREAL SDK
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xreal.com/
- group: auth
  href: https://artifacts.apis.io/xreal-technology/security/xreal-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xreal-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xreal.com
created: '2026-12-18'
description: XREAL builds augmented reality glasses for everyone, offering spatial displays and a platform for developers to create immersive experiences. The company focuses on consumer-friendly AR hardware, software SDKs, and a growing ecosystem of apps and services that bring digital content into the real world.
image: https://www.xreal.com/og-home.png
layout: provider
modified: '2026-12-18'
name: XREAL
nav: Providers
network: true
overview: 'XREAL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Augmented Reality, Hardware, and Developer Platform.


  XREAL''s developer surface includes support, changelog, API reference, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 46.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XREAL Domain Security
  slug: xreal-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xreal-technology
tags:
- Company
- Augmented Reality
- Hardware
- Developer Platform
website: https://xreal.com
---
