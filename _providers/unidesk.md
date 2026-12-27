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
- group: auth
  href: https://artifacts.apis.io/unidesk/security/unidesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unidesk-domain-security.yml
- group: company
  title: Website (redirects to Citrix App Layering)
  type: Website
  url: https://www.unidesk.com
- group: build
  title: GitHub Organization (dormant since acquisition)
  type: GitHubOrganization
  url: https://github.com/Unidesk
- group: build
  href: https://artifacts.apis.io/unidesk/packages/unidesk-packages.yml
  title: Packages (no first-party libraries; community SDK only)
  type: Packages
  url: packages/unidesk-packages.yml
- group: agent
  href: https://artifacts.apis.io/unidesk/llms/unidesk-llms.txt
  title: llms.txt (generated from catalog profile)
  type: LLMsTxt
  url: llms/unidesk-llms.txt
created: '2026-07-17'
description: Unidesk was a Marlborough, Massachusetts software company backed by Matrix Partners that pioneered application layering for virtual desktop infrastructure, packaging Windows applications and operating-system components into shareable virtual disk layers. Citrix acquired Unidesk in January 2017 and the technology lives on as Citrix App Layering. unidesk.com now 301-redirects to the Citrix App Layering product page, the GitHub organization has been dormant since the acquisition, and the company maintains no standalone API surface of its own.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unidesk.png
layout: provider
modified: '2026-07-21'
name: Unidesk
nav: Providers
network: true
overview: Unidesk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Virtualization, Desktop Virtualization, and Application Layering.
random_paper: 35
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unidesk/unidesk-2026-09-02T164856.png
security:
- kind: domain-security
  name: Unidesk Domain Security
  slug: unidesk-domain-security
  summary_line: DMARC
slug: unidesk
tags:
- Company
- Infrastructure
- Virtualization
- Desktop Virtualization
- Application Layering
- VDI
- Acquired
website: https://www.unidesk.com
---
