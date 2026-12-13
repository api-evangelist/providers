---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Monaco Agentic Access
  operation_count: 51
  slug: monaco-agentic-access
  summary_line: 51 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Accounts API from Monaco — 3 operation(s) for accounts.
  name: Monaco Accounts API
  slug: monaco-accounts-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Audiences API from Monaco — 6 operation(s) for building and maintaining named sets of contacts, seeded from an explicit id list or from a filter query over the contact field schemas.
  name: Monaco Audiences API
  slug: monaco-audiences-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Auth API from Monaco — 1 operation(s) for auth.
  name: Monaco Auth API
  slug: monaco-auth-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Campaigns API from Monaco — 7 operation(s) for creating campaigns that enroll the contacts of one or more audiences onto a sequence template, and for attaching, detaching, and enrolling into them.
  name: Monaco Campaigns API
  slug: monaco-campaigns-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Contacts API from Monaco — 3 operation(s) for contacts.
  name: Monaco Contacts API
  slug: monaco-contacts-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Meetings API from Monaco — 2 operation(s) for meetings.
  name: Monaco Meetings API
  slug: monaco-meetings-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Opportunities API from Monaco — 3 operation(s) for opportunities.
  name: Monaco Opportunities API
  slug: monaco-opportunities-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Schemas API from Monaco — 1 operation(s) for schemas.
  name: Monaco Schemas API
  slug: monaco-schemas-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Sequence Templates API from Monaco — 2 operation(s) for sequence templates.
  name: Monaco Sequence Templates API
  slug: monaco-sequence-templates-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Sequences API from Monaco — 2 operation(s) for sequences.
  name: Monaco Sequences API
  slug: monaco-sequences-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Tags API from Monaco — 2 operation(s) for tags.
  name: Monaco Tags API
  slug: monaco-tags-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Tasks API from Monaco — 3 operation(s) for tasks.
  name: Monaco Tasks API
  slug: monaco-tasks-api
- baseURL: https://api.monaco.com
  baseurl_source: declared
  description: The Users API from Monaco — 1 operation(s) for users.
  name: Monaco Users API
  slug: monaco-users-api
artifact_total: 41
collections:
- collection_type: open
  name: Monaco Public Accounts API
  slug: open-monaco-accounts-api
- collection_type: open
  name: Monaco Public Audiences API
  slug: open-monaco-audiences-api
- collection_type: open
  name: Monaco Public Accounts Auth API
  slug: open-monaco-auth-api
- collection_type: open
  name: Monaco Public Campaigns API
  slug: open-monaco-campaigns-api
- collection_type: open
  name: Monaco Public Accounts Contacts API
  slug: open-monaco-contacts-api
- collection_type: open
  name: Monaco Public Accounts Meetings API
  slug: open-monaco-meetings-api
- collection_type: open
  name: Monaco Public Accounts Opportunities API
  slug: open-monaco-opportunities-api
- collection_type: open
  name: Monaco Public Accounts Schemas API
  slug: open-monaco-schemas-api
- collection_type: open
  name: Monaco Public Accounts Sequence Templates API
  slug: open-monaco-sequence-templates-api
- collection_type: open
  name: Monaco Public Accounts Sequences API
  slug: open-monaco-sequences-api
- collection_type: open
  name: Monaco Public Accounts Tags API
  slug: open-monaco-tags-api
- collection_type: open
  name: Monaco Public Accounts Tasks API
  slug: open-monaco-tasks-api
- collection_type: open
  name: Monaco Public Accounts Users API
  slug: open-monaco-users-api
common:
- group: operate
  href: https://artifacts.apis.io/monaco/rate-limits/monaco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monaco-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.monaco.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/monaco/capabilities/monaco-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/monaco-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/monaco/overlays/monaco-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monaco-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.monaco.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monaco.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monaco.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.monaco.com/auth
- group: company
  title: ''
  type: Website
  url: https://www.monaco.com
- group: company
  title: ''
  type: Blog
  url: https://www.monaco.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.monaco.com/login
- group: start
  title: ''
  type: Login
  url: https://app.monaco.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monaco.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monaco.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monaco.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.monaco.com
- group: auth
  title: ''
  type: Security
  url: https://www.monaco.com/security
- group: auth
  href: https://artifacts.apis.io/monaco/security/monaco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monaco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/monaco/security/monaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monaco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/monaco/well-known/monaco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monaco-security.txt
- group: agent
  href: https://artifacts.apis.io/monaco/well-known/monaco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monaco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/monaco/authentication/monaco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monaco-authentication.yml
- group: agent
  href: https://artifacts.apis.io/monaco/mcp/monaco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/monaco-mcp.yml
- group: agent
  href: https://artifacts.apis.io/monaco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/monaco/llms/monaco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monaco-llms.txt
- group: design
  href: https://artifacts.apis.io/monaco/lifecycle/monaco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monaco-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/monaco/agentic-access/monaco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monaco-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/monaco/a2a/monaco-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monaco-a2a.yml
- group: build
  href: https://artifacts.apis.io/monaco/mcp/monaco-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/monaco-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/monaco/scopes/monaco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monaco-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/monaco/plans/monaco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monaco-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/monaco/terms/monaco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monaco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monaco/privacy/monaco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monaco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monaco/compliance/monaco-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monaco-compliance.yml
- group: other
  href: https://artifacts.apis.io/monaco/eligibility/monaco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monaco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monaco/ai-preferences/monaco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monaco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monaco/data-license/monaco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monaco-data-license.yml
created: '2026-07-17'
description: Monaco is an AI-native revenue platform for startups that replaces legacy CRM systems and disparate sales point solutions with a single revenue engine. It unifies a contacts/accounts database, buying signals, sequences, pipeline and opportunity tracking, meeting/call recording with AI summaries, and CRO copilot coaching. Monaco exposes a public REST API (api.monaco.com) covering contacts, accounts, opportunities, tasks, tags, meetings, sequences, sequence templates, audiences, and campaigns, plus a hosted, OAuth-secured MCP server (mcp.monaco.com), a published Agent Skill, and an A2A agent card on its docs host, so AI agents can query and act on revenue data in natural language. Founded by Sam Blond and backed by Founders Fund; the API and MCP surface are currently in Beta, and the published OpenAPI grew from 37 to 51 operations between July and August 2026 with no changelog to announce it.
finops:
- has_sources: true
  method: derived
  name: Monaco Finops
  primary_unit: credits
  service_category: ''
  slug: monaco-finops
  template: false
image: https://www.monaco.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.monaco.com over HTTP requiring OAuth; 24 tools listed.
  name: Monaco MCP Server
  slug: monaco
modified: '2026-10-06'
name: Monaco
nav: Providers
network: true
overview: 'Monaco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Audiences API, Auth API, and 10 more. Tagged areas include Company, CRM, Sales, Revenue Operations, and Artificial Intelligence.


  The Monaco catalog on APIs.io includes 1 Spectral governance ruleset.


  Monaco''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 31 more developer resources.'
plans:
- name: Monaco Plans Pricing
  plan_count: 1
  slug: monaco-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Monaco Rate Limits
  slug: monaco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Monaco API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 8
  slug: monaco-rules
scopes:
- name: Monaco Scopes
  scope_count: 0
  slug: monaco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.0
      facet: regulatory
      mean: 15.1
      score: 41.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.75
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 57.4
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 58.0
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
    score: 41.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/monaco/monaco-2026-08-07T184130.png
security:
- kind: authentication
  name: Monaco Authentication
  slug: monaco-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Monaco Domain Security
  slug: monaco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Monaco Vulnerability Disclosure
  slug: monaco-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Monaco Trust Center
  slug: monaco-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Prep an account briefing before a meeting
  slug: monaco-account-briefing
- name: Monaco
  slug: monaco-docs-integration.skill
- name: Build a tagged outbound audience
  slug: monaco-outbound-audience
- name: Run pipeline hygiene on opportunities
  slug: monaco-pipeline-hygiene
slug: monaco
tags:
- Company
- CRM
- Sales
- Revenue Operations
- Artificial Intelligence
- Contacts
- Account
- Opportunities
- Pipelines
- Go-To-Market
- MCP
- Campaigns
- Audiences
- Sales Engagement
- Agents
- A2A
website: https://www.monaco.com
---
