---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for PuppyGraph, documented at https://docs.puppygraph.com/
  name: PuppyGraph API
  slug: puppygraph-api-2
- description: PuppyGraph API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: PuppyGraph API
  slug: puppygraph-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/puppygraph/plans/puppygraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/puppygraph-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/puppygraph/rules/puppygraph-rules.yml
  title: ''
  type: Spectral
  url: rules/puppygraph-rules.yml
- group: design
  href: https://artifacts.apis.io/puppygraph/vocabulary/puppygraph-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/puppygraph-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/puppygraph/cli/puppygraph-cli.yml
  title: ''
  type: CLI
  url: cli/puppygraph-cli.yml
- group: design
  href: https://artifacts.apis.io/puppygraph/conformance/puppygraph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puppygraph-conformance.yml
- group: agent
  href: https://artifacts.apis.io/puppygraph/llms/puppygraph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puppygraph-llms.txt
- group: other
  href: https://artifacts.apis.io/puppygraph/hosts/puppygraph-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/puppygraph-hosts.yml
- group: other
  href: https://artifacts.apis.io/puppygraph/vendors/puppygraph-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/puppygraph-vendors.yml
- group: build
  href: https://artifacts.apis.io/puppygraph/packages/puppygraph-packages.yml
  title: ''
  type: SDKs
  url: packages/puppygraph-packages.yml
- group: build
  href: https://artifacts.apis.io/puppygraph/packages/puppygraph-packages.yml
  title: ''
  type: Packages
  url: packages/puppygraph-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.puppygraph.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.puppygraph.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.puppygraph.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/puppygraph
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.puppygraph.com/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.puppygraph.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.puppygraph.com/reference/work-with-scd2/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.puppygraph.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.puppygraph.com/
- group: auth
  href: https://artifacts.apis.io/puppygraph/security/puppygraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puppygraph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.puppygraph.com/
coverage:
  checked: '2026-12-20'
  detail: Docs are publicly available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 404
    url: https://docs.puppygraph.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: PuppyGraph is a graph database platform that enables developers to query and analyze data as a graph without the need for ETL processes. Its engine scales to petabytes, providing subsecond query performance for AI agents and applications. The service offers integrations, security features, and benchmarks, positioning itself as a high‑performance, AI‑ready graph engine for modern data workloads.
image: https://www.puppygraph.com/assets/og-redesign.png
layout: provider
modified: '2026-12-20'
name: PuppyGraph
nav: Providers
network: true
overview: 'PuppyGraph is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Graph Database, Artificial Intelligence, No ETL, Scalable, and Analytics.


  The PuppyGraph catalog on APIs.io includes 1 Spectral governance ruleset.


  PuppyGraph''s developer surface includes CLI, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: PuppyGraph Plans Pricing
  plan_count: 1
  slug: puppygraph-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: PuppyGraph API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: puppygraph-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PuppyGraph Domain Security
  slug: puppygraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: puppygraph
tags:
- Graph Database
- Artificial Intelligence
- No ETL
- Scalable
- Analytics
website: https://www.puppygraph.com/
---
