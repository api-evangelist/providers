---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ToolSnap Agentic Access
  operation_count: 11
  slug: toolsnap-app-agentic-access
  summary_line: 11 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mcp.toolsnap.app
  baseurl_source: declared
  description: The paid API from ToolSnap — 11 operation(s) for paid.
  name: ToolSnap Paid API
  slug: toolsnap-app-paid-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/toolsnap-app/capabilities/toolsnap-app-capability-edges.yml
  title: ToolSnap Business Capability Map
  type: CapabilityMap
  url: capabilities/toolsnap-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toolsnap-app/agentic-access/toolsnap-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolsnap-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/toolsnap-app/rules/toolsnap-app-rules.yml
  title: ''
  type: Spectral
  url: rules/toolsnap-app-rules.yml
- group: design
  href: https://artifacts.apis.io/toolsnap-app/vocabulary/toolsnap-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolsnap-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolsnap-app/errors/toolsnap-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolsnap-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolsnap-app/conformance/toolsnap-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolsnap-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolsnap-app/well-known/toolsnap-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolsnap-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolsnap-app/hosts/toolsnap-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolsnap-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolsnap-app/vendors/toolsnap-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolsnap-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toolsnap-app/security/toolsnap-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolsnap-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolsnap.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolsnap.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolsnap.app/terms
created: '2026-11-26'
description: ToolSnap provides a growing collection of free, simple online utilities that run instantly in the browser. No account, no downloads, and no waiting are required. Each tool focuses on a single task, offering a clean interface and instant results. The service aims to make everyday digital tasks effortless and accessible to all users.
layout: provider
modified: '2026-11-26'
name: ToolSnap
nav: Providers
network: true
overview: 'ToolSnap publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Paid API. Tagged areas include Calculators, Converters, Generators, and Utilities.


  The ToolSnap catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ToolSnap API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: toolsnap-app-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ToolSnap Domain Security
  slug: toolsnap-app-domain-security
  summary_line: TLSv1.3
slug: toolsnap-app
tags:
- Calculators
- Converters
- Generators
- Utilities
website: https://toolsnap.app/
---
