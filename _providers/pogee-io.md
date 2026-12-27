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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: POGEE Agentic Access
  operation_count: 3
  slug: pogee-io-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: 'Remote Streamable HTTP MCP server with no auth: search and fetch number questions, draw a random quiz question, list the numbers players get most wrong, and read today''s mission questions without answ'
  name: POGEE MCP Server
  slug: pogee-mcp-server
- baseURL: https://pogee.io
  baseurl_source: declared
  description: The Q API from POGEE, for q.
  name: POGEE Q API
  slug: pogee-io-q-api
- baseURL: https://pogee.io
  baseurl_source: declared
  description: The Q.json API from POGEE, for q.json.
  name: POGEE Q.json API
  slug: pogee-io-q-json-api
- baseURL: https://pogee.io
  baseurl_source: declared
  description: The Search.json API from POGEE, for search.json.
  name: POGEE Search.json API
  slug: pogee-io-search-json-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/pogee-io/agentic-access/pogee-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pogee-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pogee-io/plans/pogee-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pogee-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pogee-io/rules/pogee-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pogee-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/pogee-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pogee-io/conventions/pogee-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pogee-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pogee-io/errors/pogee-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pogee-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pogee-io/conformance/pogee-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pogee-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pogee-io/llms/pogee-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pogee-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pogee-io/mcp/pogee-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pogee-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pogee-io/mcp/pogee-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pogee-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pogee-io/hosts/pogee-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pogee-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pogee-io/vendors/pogee-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pogee-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pogee-io/security/pogee-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pogee-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pogee.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pogee.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pogee.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pogee.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pogee.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://pogee.io/about
created: '2026-12-25'
description: 'POGEE is a free daily number-guessing game made and operated by Greenthorn, Co. (a Delaware corporation). Its bank of past questions is published for agents and developers as a read-only, keyless JSON API and a remote MCP server: sourced, fact-checked questions whose answer is a number, each with its unit, fact, source and what real players guessed, with today''s answers withheld until the day after.'
image: https://pogee.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at pogee.io over streamable HTTP; 5 tools listed.
  name: POGEE MCP Server
  slug: pogee
modified: '2026-12-25'
name: POGEE
nav: Providers
network: true
overview: 'POGEE publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Q API, Q.json API, Search.json API, and 1 more. Tagged areas include Company, Games, Trivia, Numbers, and Facts.


  The POGEE catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: POGEE Plans Pricing
  plan_count: 1
  slug: pogee-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: POGEE Rate Limits
  slug: pogee-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: POGEE API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: pogee-io-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.3
      score: 20.6
      weight: 0.15
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 51.4
    developer_ergonomics: 1.7
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: POGEE Domain Security
  slug: pogee-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: pogee-io-browse-question-bank
  slug: pogee-io-browse-question-bank
  url: https://artifacts.apis.io/pogee-io/skills/pogee-io-browse-question-bank.md
- name: pogee-io-check-a-numeric-fact
  slug: pogee-io-check-a-numeric-fact
  url: https://artifacts.apis.io/pogee-io/skills/pogee-io-check-a-numeric-fact.md
slug: pogee-io
tags:
- Company
- Games
- Trivia
- Numbers
- Facts
- Open Data
- MCP
website: https://pogee.io/
---
