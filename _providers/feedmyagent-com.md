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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FeedMyAgent Agentic Access
  operation_count: 11
  slug: feedmyagent-com-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: 'Technology intelligence feed for AI agents: tech stack, compliance, and security news.'
  name: FeedMyAgent API
  slug: feedmyagent-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Briefs API from FeedMyAgent — 1 operation(s) for briefs.
  name: FeedMyAgent Briefs API
  slug: feedmyagent-com-briefs-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Feed.xml API from FeedMyAgent — 1 operation(s) for feed.xml.
  name: FeedMyAgent Feed.xml API
  slug: feedmyagent-com-feed-xml-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Items API from FeedMyAgent — 4 operation(s) for items.
  name: FeedMyAgent Items API
  slug: feedmyagent-com-items-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Keys API from FeedMyAgent — 1 operation(s) for keys.
  name: FeedMyAgent Keys API
  slug: feedmyagent-com-keys-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Products API from FeedMyAgent — 1 operation(s) for products.
  name: FeedMyAgent Products API
  slug: feedmyagent-com-products-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Stats API from FeedMyAgent — 1 operation(s) for stats.
  name: FeedMyAgent Stats API
  slug: feedmyagent-com-stats-api
- baseURL: https://api.feedmyagent.com
  baseurl_source: declared
  description: The Tags API from FeedMyAgent — 1 operation(s) for tags.
  name: FeedMyAgent Tags API
  slug: feedmyagent-com-tags-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/feedmyagent-com/agentic-access/feedmyagent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feedmyagent-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/rules/feedmyagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feedmyagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/json-ld/feedmyagent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedmyagent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/vocabulary/feedmyagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedmyagent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/data-model/feedmyagent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedmyagent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/errors/feedmyagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feedmyagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feedmyagent-com/conformance/feedmyagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedmyagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedmyagent-com/llms/feedmyagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedmyagent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feedmyagent-com/hosts/feedmyagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedmyagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedmyagent-com/vendors/feedmyagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedmyagent-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/feedmyagent-com/packages/feedmyagent-com-packages.yml
  title: ''
  type: SDKs
  url: packages/feedmyagent-com-packages.yml
- group: build
  href: https://artifacts.apis.io/feedmyagent-com/packages/feedmyagent-com-packages.yml
  title: ''
  type: Packages
  url: packages/feedmyagent-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.feedmyagent.com/status
- group: auth
  title: ''
  type: Security
  url: https://feedmyagent.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makash
- group: auth
  href: https://artifacts.apis.io/feedmyagent-com/authentication/feedmyagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedmyagent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/feedmyagent-com/security/feedmyagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedmyagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedmyagent.com/
created: '2026-11-07'
description: FeedMyAgent provides technology intelligence feeds tailored for AI agents, covering tech stack updates, compliance deadlines, and security advisories. The platform aggregates and curates relevant news, offering daily briefings, weekly digests, and real-time alerts to keep AI-driven applications informed and secure.
jsonld:
- class_count: 4
  name: Feedmyagent Com Context
  property_count: 12
  slug: feedmyagent-com-context
layout: provider
modified: '2026-11-07'
name: FeedMyAgent
nav: Providers
network: true
overview: 'FeedMyAgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Briefs API, Feed.xml API, Items API, and 5 more. Tagged areas include Artificial Intelligence, Technology, News, Security, and Compliance.


  The FeedMyAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FeedMyAgent''s developer surface includes authentication and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: FeedMyAgent API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: feedmyagent-com-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FeedMyAgent Authentication
  slug: feedmyagent-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FeedMyAgent Domain Security
  slug: feedmyagent-com-domain-security
  summary_line: TLSv1.3
slug: feedmyagent-com
tags:
- Artificial Intelligence
- Technology
- News
- Security
- Compliance
- Data Feed
website: https://feedmyagent.com/
---
