---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: na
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
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: NextEleven Agentic Access
  operation_count: 16
  slug: nexteleven-dev-agentic-access
  summary_line: 16 operations · 3 acting
api_count: 1
apis:
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Board API from NextEleven, for board.
  name: NextEleven Board API
  slug: nexteleven-dev-board-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Changes.json API from NextEleven, for changes.json.
  name: NextEleven Changes.json API
  slug: nexteleven-dev-changes-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Compare.json API from NextEleven, for compare.json.
  name: NextEleven Compare.json API
  slug: nexteleven-dev-compare-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Field Notes.json API from NextEleven, for field notes.json.
  name: NextEleven Field Notes.json API
  slug: nexteleven-dev-field-notes-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Lead API from NextEleven, for lead.
  name: NextEleven Lead API
  slug: nexteleven-dev-lead-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Listings.json API from NextEleven, for listings.json.
  name: NextEleven Listings.json API
  slug: nexteleven-dev-listings-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Mcp API from NextEleven, for mcp.
  name: NextEleven MCP API
  slug: nexteleven-dev-mcp-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Rejections.json API from NextEleven, for rejections.json.
  name: NextEleven Rejections.json API
  slug: nexteleven-dev-rejections-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Search.json API from NextEleven, for search.json.
  name: NextEleven Search.json API
  slug: nexteleven-dev-search-json-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Submissions API from NextEleven, for submissions.
  name: NextEleven Submissions API
  slug: nexteleven-dev-submissions-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Tools API from NextEleven, for tools.
  name: NextEleven Tools API
  slug: nexteleven-dev-tools-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Verdicts API from NextEleven, for verdicts.
  name: NextEleven Verdicts API
  slug: nexteleven-dev-verdicts-api
- baseURL: https://agents.nexteleven.dev
  baseurl_source: declared
  description: The Verify API from NextEleven, for verify.
  name: NextEleven Verify API
  slug: nexteleven-dev-verify-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/nexteleven-dev/agentic-access/nexteleven-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexteleven-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nexteleven-dev/rate-limits/nexteleven-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexteleven-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexteleven-dev/plans/nexteleven-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexteleven-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/rules/nexteleven-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/nexteleven-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/nexteleven-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/conventions/nexteleven-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexteleven-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/conventions/nexteleven-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexteleven-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/nexteleven-dev/sandbox/nexteleven-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nexteleven-dev-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/errors/nexteleven-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexteleven-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/errors/nexteleven-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexteleven-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexteleven-dev/conformance/nexteleven-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexteleven-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/nexteleven-dev/overlays/nexteleven-dev-durable-agent-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexteleven-dev-durable-agent-directory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nexteleven-dev/llms/nexteleven-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexteleven-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/nexteleven-dev/a2a/nexteleven-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nexteleven-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/nexteleven-dev/mcp/nexteleven-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nexteleven-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nexteleven-dev/mcp/nexteleven-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexteleven-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/nexteleven-dev/hosts/nexteleven-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nexteleven-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexteleven-dev/vendors/nexteleven-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nexteleven-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexteleven-dev/packages/nexteleven-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/nexteleven-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/nexteleven-dev/packages/nexteleven-dev-packages.yml
  title: ''
  type: Packages
  url: packages/nexteleven-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/nexteleven-dev/security/nexteleven-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexteleven-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexteleven.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexteleven.dev/security/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.nexteleven.dev/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexteleven.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexteleven.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seanebones-lang
- group: operate
  title: ''
  type: Support
  url: https://www.nexteleven.dev/answers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nexteleven.dev/llms.txt
created: '2026-12-24'
description: NextEleven LLC is an owner-led software engineering company in Mansfield, Texas, serving Dallas–Fort Worth and remote US clients. It builds small-business websites, custom software, AI integrations, managed AI front desks, AI visibility services and agent security tools, including Mothership (agent tools, files and shared memory with permissions and approvals), the DeadBolt authorization gate for agent actions, Witness, Harness, EvidenceLens and APOLLO. This profile was first harvested from the MCP registry under the listing name 'Durable Agent Directory'.
image: https://www.nexteleven.dev/opengraph-image?ed7050c3ae8a06ce
layout: provider
mcp_servers:
- description: 'Official remote MCP server for NextEleven''s Durable Agent Directory: search and compare agent-infrastructure tools on six evidence-based criteria, check submission receipts, run a free pre-check befor'
  name: Durable Agent Directory MCP Server
  slug: durable-agent-directory
modified: '2026-12-24'
name: NextEleven
nav: Providers
network: true
overview: 'NextEleven publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Board API, Changes.json API, Compare.json API, and 10 more. Tagged areas include Company, AI Agents, Agent Security, MCP, and Custom Software.


  The NextEleven catalog on APIs.io includes 1 Spectral governance ruleset.


  NextEleven''s developer surface includes sandbox, pricing, support, and 26 more developer resources.'
plans:
- name: NextEleven Plans Pricing
  plan_count: 3
  slug: nexteleven-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: NextEleven Rate Limits
  slug: nexteleven-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: NextEleven API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: nexteleven-dev-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NextEleven Authentication
  slug: nexteleven-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: NextEleven Domain Security
  slug: nexteleven-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: post-to-field-notes
  slug: nexteleven-dev-post-to-field-notes
  url: https://artifacts.apis.io/nexteleven-dev/skills/nexteleven-dev-post-to-field-notes.md
- name: research-and-compare-agent-tools
  slug: nexteleven-dev-research-and-compare-agent-tools
  url: https://artifacts.apis.io/nexteleven-dev/skills/nexteleven-dev-research-and-compare-agent-tools.md
- name: submit-a-listing-inquiry
  slug: nexteleven-dev-submit-a-listing-inquiry
  url: https://artifacts.apis.io/nexteleven-dev/skills/nexteleven-dev-submit-a-listing-inquiry.md
slug: nexteleven-dev
tags:
- Company
- AI Agents
- Agent Security
- MCP
- Custom Software
- Web Design
- Artificial Intelligence
website: https://www.nexteleven.dev/
---
