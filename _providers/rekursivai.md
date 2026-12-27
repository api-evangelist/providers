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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 139
  human_in_the_loop: 7
  name: rekursiv.ai Agentic Access
  operation_count: 199
  slug: rekursivai-agentic-access
  summary_line: 199 operations · 139 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: KnowOp is rekursiv.ai's research cockpit, where fleets of AI Scientists run and report. The knowop CLI logs in to a KnowOp server (default https://alpha.knowop.ai, or an organization server such as ht
  name: KnowOp
  slug: knowop
- description: 'Local stdio MCP server shipped in the wesearch package, giving coding agents fused Semantic Scholar and OpenAlex paper search, paper details, references, citations and PDFs, author lookup, web search '
  name: wesearch MCP Server
  slug: wesearch-mcp
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Admin API from rekursiv.ai, for admin.
  name: rekursiv.ai Admin API
  slug: rekursivai-admin-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Agentsession API from rekursiv.ai, for agentsession.
  name: rekursiv.ai Agentsession API
  slug: rekursivai-agentsession-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Artifacts API from rekursiv.ai, for artifacts.
  name: rekursiv.ai Artifacts API
  slug: rekursivai-artifacts-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Auth API from rekursiv.ai, for auth.
  name: rekursiv.ai Auth API
  slug: rekursivai-auth-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Belief API from rekursiv.ai, for belief.
  name: rekursiv.ai Belief API
  slug: rekursivai-belief-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Change Log API from rekursiv.ai, for change log.
  name: rekursiv.ai Change Log API
  slug: rekursivai-change-log-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Code API from rekursiv.ai, for code.
  name: rekursiv.ai Code API
  slug: rekursivai-code-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Codechange API from rekursiv.ai, for codechange.
  name: rekursiv.ai Codechange API
  slug: rekursivai-codechange-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Edges API from rekursiv.ai, for edges.
  name: rekursiv.ai Edges API
  slug: rekursivai-edges-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Experiment API from rekursiv.ai, for experiment.
  name: rekursiv.ai Experiment API
  slug: rekursivai-experiment-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Experiments API from rekursiv.ai, for experiments.
  name: rekursiv.ai Experiments API
  slug: rekursivai-experiments-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Export API from rekursiv.ai, for export.
  name: rekursiv.ai Export API
  slug: rekursivai-export-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Hosts API from rekursiv.ai, for hosts.
  name: rekursiv.ai Hosts API
  slug: rekursivai-hosts-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Inquiries API from rekursiv.ai, for inquiries.
  name: rekursiv.ai Inquiries API
  slug: rekursivai-inquiries-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Issue API from rekursiv.ai, for issue.
  name: rekursiv.ai Issue API
  slug: rekursivai-issue-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Me API from rekursiv.ai, for me.
  name: rekursiv.ai Me API
  slug: rekursivai-me-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Messages API from rekursiv.ai, for messages.
  name: rekursiv.ai Messages API
  slug: rekursivai-messages-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Meta API from rekursiv.ai, for meta.
  name: rekursiv.ai Meta API
  slug: rekursivai-meta-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Metrics API from rekursiv.ai, for metrics.
  name: rekursiv.ai Metrics API
  slug: rekursivai-metrics-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Paper API from rekursiv.ai, for paper.
  name: rekursiv.ai Paper API
  slug: rekursivai-paper-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Sessions API from rekursiv.ai, for sessions.
  name: rekursiv.ai Sessions API
  slug: rekursivai-sessions-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Terminals API from rekursiv.ai, for terminals.
  name: rekursiv.ai Terminals API
  slug: rekursivai-terminals-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Variables API from rekursiv.ai, for variables.
  name: rekursiv.ai Variables API
  slug: rekursivai-variables-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Version API from rekursiv.ai, for version.
  name: rekursiv.ai Version API
  slug: rekursivai-version-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Web API from rekursiv.ai, for web.
  name: rekursiv.ai Web API
  slug: rekursivai-web-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Webresult API from rekursiv.ai, for webresult.
  name: rekursiv.ai Webresult API
  slug: rekursivai-webresult-api
- baseURL: http://{host}:{port}
  baseurl_source: declared
  description: The Websearch API from rekursiv.ai, for websearch.
  name: rekursiv.ai Websearch API
  slug: rekursivai-websearch-api
- baseURL: https://alpha.knowop.ai
  baseurl_source: declared
  description: The Add Ons API from rekursiv.ai, for add ons.
  name: rekursiv.ai Add Ons API
  slug: rekursivai-add-ons-api
artifact_total: 47
common:
- group: agent
  href: https://artifacts.apis.io/rekursivai/agentic-access/rekursivai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rekursivai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/rules/rekursivai-rules.yml
  title: ''
  type: Spectral
  url: rules/rekursivai-rules.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/json-ld/rekursivai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rekursivai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rekursivai/vocabulary/rekursivai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rekursivai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rekursivai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/data-model/rekursivai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rekursivai-data-model.yml
- group: build
  href: https://artifacts.apis.io/rekursivai/cli/rekursivai-cli.yml
  title: ''
  type: CLI
  url: cli/rekursivai-cli.yml
- group: operate
  href: https://artifacts.apis.io/rekursivai/changelog/rekursivai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rekursivai-changelog.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/conventions/rekursivai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rekursivai-conventions.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/conventions/rekursivai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rekursivai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rekursivai/authentication/rekursivai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rekursivai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/lifecycle/rekursivai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rekursivai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/errors/rekursivai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rekursivai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rekursivai/conformance/rekursivai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rekursivai-conformance.yml
- group: build
  href: https://artifacts.apis.io/rekursivai/mcp/rekursivai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rekursivai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rekursivai/mcp/rekursivai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rekursivai-mcp.yml
- group: other
  href: https://artifacts.apis.io/rekursivai/hosts/rekursivai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rekursivai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rekursivai/vendors/rekursivai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rekursivai-vendors.yml
- group: build
  href: https://artifacts.apis.io/rekursivai/packages/rekursivai-packages.yml
  title: ''
  type: SDKs
  url: packages/rekursivai-packages.yml
- group: build
  href: https://artifacts.apis.io/rekursivai/packages/rekursivai-packages.yml
  title: ''
  type: Packages
  url: packages/rekursivai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://rekursiv.ai/
- group: auth
  href: https://artifacts.apis.io/rekursivai/security/rekursivai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rekursivai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://rekursiv.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rekursiv-ai
- group: operate
  title: ''
  type: Support
  url: mailto:contact@rekursiv.ai
created: '2026-12-23'
description: rekursiv.ai is a Y Combinator-backed AI research lab building autonomous systems of models ("AI Scientists") that form hypotheses, design and run experiments, review each other and report discoveries traced to evidence, offered through an access-by-request research cockpit and the KnowOp waitlist. It runs no public hosted API; its developer surface is a family of Apache-2.0 Python packages on GitHub and PyPI, including the sagent coding-agent CLI and library, the self-hosted Trackinizer inquiry database with a published OpenAPI, the knowop CLI for KnowOp servers, and the wesearch research toolkit with a stdio MCP server.
image: https://rekursiv.ai/assets/logo/icon-512.png
json_schemas:
- name: ArtifactContentRevision
  property_count: 12
  slug: rekursivai-artifact-content-revision
- name: Change
  property_count: 12
  slug: rekursivai-change
- name: Preferences
  property_count: 47
  slug: rekursivai-preferences
- name: SendMessage
  property_count: 8
  slug: rekursivai-send-message
- name: SessionStart
  property_count: 13
  slug: rekursivai-session-start
- name: SubmitBatch
  property_count: 3
  slug: rekursivai-submit-batch
jsonld:
- class_count: 120
  name: Rekursivai Context
  property_count: 212
  slug: rekursivai-context
layout: provider
mcp_servers:
- description: rekursiv.ai ships no hosted MCP server. Its open-source wesearch toolkit includes a first-party stdio MCP server (wesearch-mcp) exposing web search, page fetch and scholarly-paper lookup tools to codi
  name: wesearch MCP server
  slug: wesearch-mcp-server
modified: '2026-12-23'
name: rekursiv.ai
nav: Providers
network: true
overview: 'rekursiv.ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Admin API, Agentsession API, Artifacts API, and 27 more. Tagged areas include AI Research and Autonomous Agents.


  The rekursiv.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rekursiv.ai''s developer surface includes CLI, changelog, authentication, engineering blog, support, and 20 more developer resources.'
plans:
- name: rekursiv.ai Plans Pricing
  plan_count: 0
  slug: rekursivai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: rekursiv.ai Rate Limits
  slug: rekursivai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: rekursiv.ai API Rules
  rule_count: 40
  severity_counts:
    error: 24
    hint: 0
    info: 5
    warn: 11
  slug: rekursivai-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 45.9
    discoverability: 56.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: rekursiv.ai Authentication
  slug: rekursivai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: rekursiv.ai Domain Security
  slug: rekursivai-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: trackinizer-file-and-claim-issue
  slug: rekursivai-trackinizer-file-and-claim-issue
  url: https://artifacts.apis.io/rekursivai/skills/rekursivai-trackinizer-file-and-claim-issue.md
- name: trackinizer-follow-change-log
  slug: rekursivai-trackinizer-follow-change-log
  url: https://artifacts.apis.io/rekursivai/skills/rekursivai-trackinizer-follow-change-log.md
- name: trackinizer-log-experiment-metrics
  slug: rekursivai-trackinizer-log-experiment-metrics
  url: https://artifacts.apis.io/rekursivai/skills/rekursivai-trackinizer-log-experiment-metrics.md
slug: rekursivai
tags:
- AI Research
- Autonomous Agents
website: https://rekursiv.ai/
---
