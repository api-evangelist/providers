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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Selector Agentic Access
  operation_count: 6
  slug: selector-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: End-User Features
  name: Selector API
  slug: selector-api
- description: The Labs API from Selector, for labs.
  name: Selector Labs API
  slug: selector-labs-api
- description: The Limits API from Selector, for limits.
  name: Selector Limits API
  slug: selector-limits-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/selector/agentic-access/selector-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selector-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/selector/rules/selector-rules.yml
  title: ''
  type: Spectral
  url: rules/selector-rules.yml
- group: design
  href: https://artifacts.apis.io/selector/json-ld/selector-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selector-context.jsonld
- group: design
  href: https://artifacts.apis.io/selector/vocabulary/selector-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selector-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selector/data-model/selector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selector-data-model.yml
- group: design
  href: https://artifacts.apis.io/selector/errors/selector-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selector-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selector/conformance/selector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selector-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selector/well-known/selector-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selector-well-known.yml
- group: other
  href: https://artifacts.apis.io/selector/hosts/selector-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/selector-hosts.yml
- group: other
  href: https://artifacts.apis.io/selector/vendors/selector-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/selector-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selector.ai/terms-and-conditions-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selector.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.selector.ai/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.selector.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.selector.ai/docs/getting-started/introduction-v1/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.selector.ai/
- group: auth
  href: https://artifacts.apis.io/selector/authentication/selector-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selector-authentication.yml
- group: auth
  href: https://artifacts.apis.io/selector/security/selector-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/selector-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/selector/security/selector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selector-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.selector.ai
created: '2026-12-21'
description: Selector provides AI‑driven network observability and automation, enabling enterprises to detect issues, reduce MTTR, and gain unified visibility across hybrid infrastructure. Their platform offers AIOps, agentic NetOps, and a data‑foundation for end‑to‑end monitoring and root‑cause analysis.
image: https://www.selector.ai/wp-content/uploads/2026/01/Thumbnail.png
jsonld:
- class_count: 7
  name: Selector Context
  property_count: 25
  slug: selector-context
layout: provider
modified: '2026-12-21'
name: Selector
nav: Providers
network: true
overview: 'Selector publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Labs API, Limits API, and 1 more. Tagged areas include Networks, Observability, Artificial Intelligence, AIOps, and Automation.


  The Selector catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Selector''s developer surface includes engineering blog, getting-started guide, documentation, authentication, and 16 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Selector API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: selector-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 53.8
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Selector Authentication
  slug: selector-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Selector Domain Security
  slug: selector-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Selector Trust Center
  slug: selector-trust-center
  summary_line: trust center published
slug: selector
tags:
- Networks
- Observability
- Artificial Intelligence
- AIOps
- Automation
- Company
website: https://www.selector.ai
---
