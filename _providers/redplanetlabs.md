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
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: In-cluster HTTP+JSON RPC surface exposed by Rama Supervisors (default port 2000) for appending to depots, querying PStates by navigation path, and invoking query topologies. POST-only; no application-
  name: Rama REST API
  slug: rama-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://redplanetlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://redplanetlabs.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://redplanetlabs.com/docs/~/rest.html
- group: start
  title: ''
  type: GettingStarted
  url: https://redplanetlabs.com/docs/~/tutorial1.html
- group: commercial
  title: ''
  type: Pricing
  url: https://redplanetlabs.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.redplanetlabs.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.redplanetlabs.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redplanetlabs
- group: build
  href: https://artifacts.apis.io/redplanetlabs/packages/redplanetlabs-packages.yml
  title: ''
  type: SDKs
  url: packages/redplanetlabs-packages.yml
- group: build
  href: https://artifacts.apis.io/redplanetlabs/packages/redplanetlabs-packages.yml
  title: ''
  type: Packages
  url: packages/redplanetlabs-packages.yml
- group: build
  href: https://artifacts.apis.io/redplanetlabs/cli/redplanetlabs-cli.yml
  title: ''
  type: CLI
  url: cli/redplanetlabs-cli.yml
- group: design
  href: https://artifacts.apis.io/redplanetlabs/conventions/redplanetlabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redplanetlabs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/redplanetlabs/authentication/redplanetlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redplanetlabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/redplanetlabs/errors/redplanetlabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redplanetlabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redplanetlabs/conformance/redplanetlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redplanetlabs-conformance.yml
- group: design
  href: https://artifacts.apis.io/redplanetlabs/lifecycle/redplanetlabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/redplanetlabs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/redplanetlabs/changelog/redplanetlabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redplanetlabs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/redplanetlabs/mcp/redplanetlabs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/redplanetlabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/redplanetlabs/llms/redplanetlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redplanetlabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/redplanetlabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/redplanetlabs/well-known/redplanetlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redplanetlabs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/redplanetlabs/security/redplanetlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redplanetlabs-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://redplanetlabs.com/download
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/redplanetlabs
created: '2026-07-17'
description: Red Planet Labs builds Rama, a unified backend platform for the JVM (Java/Clojure) that consolidates databases, queues, workers, and infrastructure into a single programming model — aiming to reduce backend complexity by up to 100x while providing ACID semantics, reactive queries, fine-grained change detection, and linear scalability. Rama exposes a REST API (an in-cluster HTTP+JSON RPC surface for depot appends, PState queries, and query-topology invokes), ships a `rama` operations CLI, publishes Maven client libraries under the com.rpl groupId, open-sources the Specter data-navigation library, and provides first-party Agent Skills for authoring Rama backends. Surfaced as a portfolio company of Kindred Ventures and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redplanetlabs.png
layout: provider
modified: '2026-08-08'
name: Redplanetlabs
nav: Providers
network: true
overview: 'Redplanetlabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backend Platform, Database, Distributed Systems, and JVM.


  Redplanetlabs'' developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, CLI, authentication, and 17 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 24.4
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redplanetlabs/redplanetlabs-2026-09-02T153157.png
security:
- kind: authentication
  name: Redplanetlabs Authentication
  slug: redplanetlabs-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Redplanetlabs Domain Security
  slug: redplanetlabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redplanetlabs
tags:
- Company
- Backend Platform
- Database
- Distributed Systems
- JVM
- Developer Tools
- Clojure
website: https://redplanetlabs.com/
---
