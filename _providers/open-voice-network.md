---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the Open Voice Network, providing programmatic access to open standards and interoperability frameworks for AI-enabled voice assistance systems across platforms and devices.
  name: Open Voice Network API
  slug: open-voice-network-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/open-voice-network/plans/open-voice-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-voice-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-voice-network/rate-limits/open-voice-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-voice-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-voice-network/finops/open-voice-network-finops.yml
  title: ''
  type: FinOps
  url: finops/open-voice-network-finops.yml
- group: company
  title: ''
  type: Website
  url: https://openvoicenetwork.org
- group: auth
  href: https://artifacts.apis.io/open-voice-network/security/open-voice-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-voice-network-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-voice-network
- group: docs
  title: Open Voice Network Documentation
  type: Documentation
  url: https://openvoicenetwork.org/resources/
- group: build
  title: Open Voice Network GitHub
  type: GitHubOrg
  url: https://github.com/open-voice-network
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openvoicenetwork.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: The Open Voice Network is a Linux Foundation project advancing open standards for AI-enabled voice assistance systems. Its core initiatives around TrustMark and interoperability promote ethical, accessible, and interoperable voice technology across platforms and devices.
finops:
- has_sources: false
  method: generated
  name: Open Voice Network Finops
  primary_unit: request
  service_category: API
  slug: open-voice-network-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-voice-network.png
layout: provider
modified: '2026-09-16'
name: Open Voice Network
nav: Providers
network: true
overview: 'Open Voice Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Linux Foundation, Standards, and Voice.


  Open Voice Network''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Open Voice Network Plans Pricing
  plan_count: 3
  slug: open-voice-network-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Open Voice Network Rate Limits
  slug: open-voice-network-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 11.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-voice-network/open-voice-network-2026-06-20T190859.png
security:
- kind: domain-security
  name: Open Voice Network Domain Security
  slug: open-voice-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-voice-network
tags:
- Artificial Intelligence
- Linux Foundation
- Standards
- Voice
website: https://openvoicenetwork.org
---
