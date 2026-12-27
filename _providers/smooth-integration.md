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
  href: https://artifacts.apis.io/smooth-integration/hosts/smooth-integration-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smooth-integration-hosts.yml
- group: build
  href: https://artifacts.apis.io/smooth-integration/packages/smooth-integration-packages.yml
  title: ''
  type: SDKs
  url: packages/smooth-integration-packages.yml
- group: build
  href: https://artifacts.apis.io/smooth-integration/packages/smooth-integration-packages.yml
  title: ''
  type: Packages
  url: packages/smooth-integration-packages.yml
- group: auth
  href: https://artifacts.apis.io/smooth-integration/security/smooth-integration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smooth-integration-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smooth-integration.com/
coverage:
  checked: '2026-10-21'
  detail: No public API documentation or contracts were discoverable; the provider's site was unreachable.
  evidence:
  - status: unreachable
    url: https://smooth-integration.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Smooth Integration provides integration services and middleware solutions for connecting disparate software systems. The company focuses on simplifying data exchange, automating workflows, and offering customizable APIs to enable seamless communication between enterprise applications. Their platform supports various protocols and data formats, aiming to reduce integration complexity for businesses of all sizes.
layout: provider
modified: '2026-10-21'
name: Smooth Integration
nav: Providers
network: true
overview: Smooth Integration is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Middleware, Automation, and Enterprise.
random_paper: 19
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smooth Integration Domain Security
  slug: smooth-integration-domain-security
  summary_line: DMARC
slug: smooth-integration
tags:
- Integration
- Middleware
- Automation
- Enterprise
website: https://smooth-integration.com/
---
