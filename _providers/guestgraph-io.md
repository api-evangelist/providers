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
    agent_skills: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: guestgraph-io Agentic Access
  operation_count: 8
  slug: guestgraph-io-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.guestgraph.io
  baseurl_source: declared
  description: What an operator calls
  name: guestgraph-io Operations API
  slug: guestgraph-io-operations-api
- baseURL: https://api.guestgraph.io
  baseurl_source: declared
  description: What Apaleo calls
  name: guestgraph-io Webhook API
  slug: guestgraph-io-webhook-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/guestgraph-io/agentic-access/guestgraph-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guestgraph-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/guestgraph-io/rules/guestgraph-io-rules.yml
  title: ''
  type: Spectral
  url: rules/guestgraph-io-rules.yml
- group: design
  href: https://artifacts.apis.io/guestgraph-io/json-ld/guestgraph-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guestgraph-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/guestgraph-io/vocabulary/guestgraph-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guestgraph-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/guestgraph-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guestgraph-io/data-model/guestgraph-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guestgraph-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/guestgraph-io/errors/guestgraph-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/guestgraph-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/guestgraph-io/conformance/guestgraph-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guestgraph-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/guestgraph-io/hosts/guestgraph-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guestgraph-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/guestgraph-io/vendors/guestgraph-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guestgraph-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guestgraph.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/guestgraph
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/guestgraph/engine/blob/main/docs/matching.md
- group: auth
  href: https://artifacts.apis.io/guestgraph-io/authentication/guestgraph-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guestgraph-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/guestgraph-io/security/guestgraph-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guestgraph-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guestgraph.io/
created: '2026-11-10'
description: 'guestgraph-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://guestgraph.io/og.png
json_schemas:
- name: ApaleoEvent
  property_count: 9
  slug: guestgraph-io-apaleo-event
- name: Run
  property_count: 12
  slug: guestgraph-io-run
- name: RunStarted
  property_count: 1
  slug: guestgraph-io-run-started
- name: Status
  property_count: 1
  slug: guestgraph-io-status
- name: SubscriptionRemoved
  property_count: 6
  slug: guestgraph-io-subscription-removed
- name: SubscriptionState
  property_count: 4
  slug: guestgraph-io-subscription-state
jsonld:
- class_count: 6
  name: Guestgraph Io Context
  property_count: 35
  slug: guestgraph-io-context
layout: provider
modified: '2026-11-10'
name: guestgraph-io
nav: Providers
network: true
overview: 'guestgraph-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Operations API and Webhook API. Tagged areas include Identity, Guest Data, Hotels, Open Source, and Graph.


  The guestgraph-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  guestgraph-io''s developer surface includes documentation, authentication, and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: guestgraph-io API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 1
  slug: guestgraph-io-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 22.7
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guestgraph-io/guestgraph-io-2026-12-08T213548.png
security:
- kind: authentication
  name: guestgraph-io Authentication
  slug: guestgraph-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: guestgraph-io Domain Security
  slug: guestgraph-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: guestgraph-io-start-full-sync
  slug: guestgraph-io-start-full-sync
  url: https://artifacts.apis.io/guestgraph-io/skills/guestgraph-io-start-full-sync.md
slug: guestgraph-io
tags:
- Identity
- Guest Data
- Hotels
- Open Source
- Graph
website: https://guestgraph.io/
---
