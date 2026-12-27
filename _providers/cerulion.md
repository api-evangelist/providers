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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified robot API enabling control, telemetry, and data streaming for commercial robots.
  name: Cerulion API
  slug: cerulion-api-2
- baseURL: https://mcp.cerulion.com
  baseurl_source: declared
  description: Cerulion API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Cerulion API
  slug: cerulion-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/cerulion/rules/cerulion-rules.yml
  title: ''
  type: Spectral
  url: rules/cerulion-rules.yml
- group: design
  href: https://artifacts.apis.io/cerulion/vocabulary/cerulion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cerulion-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cerulion/conformance/cerulion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cerulion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cerulion/llms/cerulion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cerulion-llms.txt
- group: other
  href: https://artifacts.apis.io/cerulion/a2a/cerulion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cerulion-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cerulion/well-known/cerulion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cerulion-well-known.yml
- group: other
  href: https://artifacts.apis.io/cerulion/hosts/cerulion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cerulion-hosts.yml
- group: other
  href: https://artifacts.apis.io/cerulion/vendors/cerulion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cerulion-vendors.yml
- group: build
  href: https://artifacts.apis.io/cerulion/packages/cerulion-packages.yml
  title: ''
  type: SDKs
  url: packages/cerulion-packages.yml
- group: build
  href: https://artifacts.apis.io/cerulion/packages/cerulion-packages.yml
  title: ''
  type: Packages
  url: packages/cerulion-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.cerulion.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerulion.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://cerulion.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cerulion.com/cerulion/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cerulion.com/cerulion/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cerulion.com/
- group: auth
  href: https://artifacts.apis.io/cerulion/security/cerulion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerulion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cerulion.com
created: '2026-12-13'
description: Cerulion provides a unified robot API that enables software teams to integrate commercial robots—such as quadrupeds, mobile platforms, and robotic arms—into their products. The platform abstracts robot hardware complexities, offering standardized endpoints for robot control, telemetry, and data streaming, facilitating rapid development of robotics-enabled applications across industries.
image: https://cerulion.com/og-card.png
layout: provider
modified: '2026-12-13'
name: Cerulion
nav: Providers
network: true
overview: 'Cerulion is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Integration, Automation, and Platform.


  The Cerulion catalog on APIs.io includes 1 Spectral governance ruleset.


  Cerulion''s developer surface includes engineering blog, API reference, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Cerulion API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: cerulion-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cerulion Domain Security
  slug: cerulion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cerulion
tags:
- Robotics
- Integration
- Automation
- Platform
website: https://www.cerulion.com
---
