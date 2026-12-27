---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Senzing API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Senzing API
  slug: senzing-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/senzing-com/plans/senzing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/senzing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/senzing-com/rules/senzing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/senzing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/senzing-com/vocabulary/senzing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/senzing-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/senzing-com/changelog/senzing-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/senzing-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/senzing-com/conformance/senzing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/senzing-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/senzing-com/a2a/senzing-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/senzing-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/senzing-com/mcp/senzing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/senzing-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/senzing-com/well-known/senzing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/senzing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/senzing-com/hosts/senzing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/senzing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/senzing-com/vendors/senzing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/senzing-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://senzing.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://senzing.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://senzing.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://senzing.com/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/senzing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://senzing.com/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://senzing.com/releases/
- group: company
  title: ''
  type: Blog
  url: https://senzing.com/blog/
- group: auth
  href: https://artifacts.apis.io/senzing-com/security/senzing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senzing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senzing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://senzing.com/senzing-sdk/
- group: docs
  title: ''
  type: APIReference
  url: https://senzing.com/senzing-sdk/
- group: start
  title: ''
  type: GettingStarted
  url: https://senzing.com/try-senzing/
- group: commercial
  title: ''
  type: Pricing
  url: https://senzing.com/pricing/
created: '2026-11-24'
description: Senzing provides real‑time entity resolution software that enables organizations to accurately identify, link, and manage data about people, places, and things. Their AI‑driven engine supports use cases such as fraud detection, customer 360, compliance, and knowledge graph creation, delivering explainable, principle‑based matching across large data sets. Senzing’s platform is available on‑premises and in the cloud, with SDKs, APIs, and managed services to integrate into enterprise workflows.
image: https://senzing.com/wp-content/uploads/2026/10/Senzing-Featured-Image-2026.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.senzing.com.
  name: Senzing MCP Server
  slug: senzing-com-mcp-yml
modified: '2026-11-24'
name: Senzing
nav: Providers
network: true
overview: 'Senzing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entity Resolution, Artificial Intelligence, Data Quality, and Fraud Prevention.


  The Senzing catalog on APIs.io includes 1 Spectral governance ruleset.


  Senzing''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: Senzing Plans Pricing
  plan_count: 2
  slug: senzing-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Senzing API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: senzing-com-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 39.5
    discoverability: 70.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Senzing Domain Security
  slug: senzing-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: senzing-com
tags:
- Company
- Entity Resolution
- Artificial Intelligence
- Data Quality
- Fraud Prevention
website: https://senzing.com/
---
