---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Plumbkit Agentic Access
  operation_count: 18
  slug: plumbkit-dev-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- baseURL: https://plumbkit.dev
  baseurl_source: declared
  description: The Tools API from Plumbkit — 17 operation(s) for tools.
  name: Plumbkit Tools API
  slug: plumbkit-dev-tools-api
- baseURL: https://plumbkit.dev
  baseurl_source: declared
  description: The Usage API from Plumbkit — 1 operation(s) for usage.
  name: Plumbkit Usage API
  slug: plumbkit-dev-usage-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/plumbkit-dev/capabilities/plumbkit-dev-capability-edges.yml
  title: Plumbkit Business Capability Map
  type: CapabilityMap
  url: capabilities/plumbkit-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plumbkit-dev/agentic-access/plumbkit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plumbkit-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/plumbkit-dev/rules/plumbkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/plumbkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/plumbkit-dev/errors/plumbkit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plumbkit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plumbkit-dev/conformance/plumbkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plumbkit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plumbkit-dev/llms/plumbkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plumbkit-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/plumbkit-dev/hosts/plumbkit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plumbkit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/plumbkit-dev/vendors/plumbkit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plumbkit-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plumbkit-dev/authentication/plumbkit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plumbkit-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plumbkit-dev/security/plumbkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumbkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plumbkit.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://plumbkit.dev/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plumbkit.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plumbkit.dev/privacy
created: '2026-11-21'
description: Plumbkit provides exact, instant utilities for AI agents, offering tools for dates, time zones, business days, math, unit conversion, character counts, and validation. It exposes both an MCP server and a REST API, enabling AI models to perform reliable calculations and data handling without errors. The service aims to correct common model mistakes by delivering precise, trustworthy results for a wide range of everyday computational tasks.
layout: provider
modified: '2026-11-21'
name: Plumbkit
nav: Providers
network: true
overview: 'Plumbkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Tools API and Usage API. Tagged areas include Company, Artificial Intelligence, Utilities, Date/Time, and Math.


  The Plumbkit catalog on APIs.io includes 1 Spectral governance ruleset.


  Plumbkit''s developer surface includes authentication, API reference, and 12 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Plumbkit API Rules
  rule_count: 37
  severity_counts:
    error: 28
    hint: 0
    info: 8
    warn: 1
  slug: plumbkit-dev-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 13.2
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plumbkit Authentication
  slug: plumbkit-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Plumbkit Domain Security
  slug: plumbkit-dev-domain-security
  summary_line: TLSv1.3
slug: plumbkit-dev
tags:
- Company
- Artificial Intelligence
- Utilities
- Date/Time
- Math
- Conversion
website: https://plumbkit.dev/
---
