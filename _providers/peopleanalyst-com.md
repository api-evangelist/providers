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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PeopleAnalyst Agentic Access
  operation_count: 16
  slug: peopleanalyst-com-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 1
apis:
- baseURL: https://peopleanalyst.com
  baseurl_source: declared
  description: Free product/argument/evidence feeds (the AI-inbound discoverability layer).
  name: PeopleAnalyst Marketing Feeds API
  slug: peopleanalyst-com-marketing-feeds-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/peopleanalyst-com/agentic-access/peopleanalyst-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peopleanalyst-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peopleanalyst-com/rules/peopleanalyst-com-rules.yml
  title: ''
  type: Spectral
  url: rules/peopleanalyst-com-rules.yml
- group: design
  href: https://artifacts.apis.io/peopleanalyst-com/vocabulary/peopleanalyst-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peopleanalyst-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peopleanalyst-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peopleanalyst-com/errors/peopleanalyst-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peopleanalyst-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peopleanalyst-com/conformance/peopleanalyst-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peopleanalyst-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peopleanalyst-com/llms/peopleanalyst-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peopleanalyst-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/peopleanalyst-com/mcp/peopleanalyst-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peopleanalyst-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/peopleanalyst-com/hosts/peopleanalyst-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peopleanalyst-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/peopleanalyst-com/vendors/peopleanalyst-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peopleanalyst-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://peopleanalyst.com/tools/onboarding-plan
- group: auth
  href: https://artifacts.apis.io/peopleanalyst-com/security/peopleanalyst-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleanalyst-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peopleanalyst.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peopleanalyst.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://peopleanalyst.com/guides
- group: start
  title: ''
  type: Login
  url: https://peopleanalyst.com/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peopleanalyst.com/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://peopleanalyst.com/research/ai-human-interaction/roadmap
- group: operate
  title: ''
  type: Support
  url: https://peopleanalyst.com/help
- group: auth
  title: ''
  type: TrustCenter
  url: https://peopleanalyst.com/trust/grounding
created: '2026-11-20'
description: PeopleAnalyst provides a learning and reference platform for people analytics professionals, offering guides, tools, metrics, and research to help organizations build evidence‑based HR functions. The site hosts a library of surveys, statistical analysis methods, and practical tools for measuring turnover, cost‑per‑hire, and employee engagement, alongside community answers and expert essays. It aims to improve data‑driven decision making in talent management and organizational development.
image: https://peopleanalyst.com/opengraph-image?994b27db921a301d
layout: provider
mcp_servers:
- description: Remote MCP server at peopleanalyst.com.
  name: PeopleAnalyst MCP Server
  slug: peopleanalyst-com-mcp-yml
modified: '2026-11-20'
name: PeopleAnalyst
nav: Providers
network: true
overview: 'PeopleAnalyst publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Marketing Feeds API. Tagged areas include People Analytics, Learning, Reference, Guides, and Tools.


  The PeopleAnalyst catalog on APIs.io includes 1 Spectral governance ruleset.


  PeopleAnalyst''s developer surface includes getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PeopleAnalyst API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: peopleanalyst-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 19.2
    discoverability: 75.0
    operational_transparency: 2.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PeopleAnalyst Domain Security
  slug: peopleanalyst-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: peopleanalyst-com-marketing-feeds
  slug: peopleanalyst-com-marketing-feeds
  url: https://artifacts.apis.io/peopleanalyst-com/skills/peopleanalyst-com-marketing-feeds.md
slug: peopleanalyst-com
tags:
- People Analytics
- Learning
- Reference
- Guides
- Tools
- HR metrics
- Community
website: https://peopleanalyst.com/
---
