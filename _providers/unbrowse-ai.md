---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 6
  name: unbrowse-ai Agentic Access
  operation_count: 176
  slug: unbrowse-ai-agentic-access
  summary_line: 176 operations · 86 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: Who is signed in and what they have used.
  name: unbrowse-ai Account API
  slug: unbrowse-ai-account-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: What the workspace enabled, by app; tool scopes with their own MCP URL (/mcp/{slug}); switch tools off; unpublish and republish.
  name: unbrowse-ai Apps & tools API
  slug: unbrowse-ai-apps-tools-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: Find the tools Unbrowse knows (the user's own and the public index).
  name: unbrowse-ai Capabilities API
  slug: unbrowse-ai-capabilities-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Apps' own MCP servers (Linear, Notion, GitHub…) and Composio toolkits (Gmail, Calendar…) connected with the person's own account; their tools are called through Unbrowse.
  name: unbrowse-ai Connected apps API
  slug: unbrowse-ai-connected-apps-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'Teach Unbrowse a site: it explores the site in the cloud browser and compiles tools.'
  name: unbrowse-ai Indexing API
  slug: unbrowse-ai-indexing-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: Learn a capability from recorded traffic (HAR or traces); read what was learned.
  name: unbrowse-ai Learning API
  slug: unbrowse-ai-learning-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'The password manager: logins go in, only masked hints come out. Sites are signed in to by Unbrowse''s browser.'
  name: unbrowse-ai Logins & vault API
  slug: unbrowse-ai-logins-vault-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Every app with its tools, public: search, categories, official MCP servers, agent-readiness.'
  name: unbrowse-ai Marketplace API
  slug: unbrowse-ai-marketplace-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'For agent builders: an org, its keys, one workspace per end user, and one-time connect links for end users'' logins.'
  name: unbrowse-ai Orgs API
  slug: unbrowse-ai-orgs-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'Read any page by URL (scrape): HTML, markdown, text or links, with its real status and timing.'
  name: unbrowse-ai Pages API
  slug: unbrowse-ai-pages-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'Recorded browser sessions: list, read, search and ask across them.'
  name: unbrowse-ai Replays API
  slug: unbrowse-ai-replays-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'Do a task on a website: start, follow, answer what it needs, cancel.'
  name: unbrowse-ai Runs API
  slug: unbrowse-ai-runs-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  description: 'A question in plain words, compiled once into an API: typed params, a pinned tool, the same shape every call, and an optional cache.'
  name: unbrowse-ai Saved queries API
  slug: unbrowse-ai-saved-queries-api
- baseURL: https://api.unbrowse.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'The public index: 8,000+ sites, each with its own tools and OpenAPI spec.'
  name: unbrowse-ai Sites API
  slug: unbrowse-ai-sites-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/unbrowse-ai/capabilities/unbrowse-ai-capability-edges.yml
  title: unbrowse-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/unbrowse-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unbrowse-ai/mcp/unbrowse-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/unbrowse-ai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/unbrowse-ai/well-known/unbrowse-ai-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unbrowse-ai-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/unbrowse-ai/agentic-access/unbrowse-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unbrowse-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/rules/unbrowse-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/unbrowse-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/json-ld/unbrowse-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unbrowse-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/vocabulary/unbrowse-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unbrowse-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unbrowse-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/data-model/unbrowse-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unbrowse-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/conventions/unbrowse-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unbrowse-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/conventions/unbrowse-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unbrowse-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unbrowse-ai/authentication/unbrowse-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unbrowse-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/errors/unbrowse-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unbrowse-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unbrowse-ai/conformance/unbrowse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unbrowse-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unbrowse-ai/llms/unbrowse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unbrowse-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/unbrowse-ai/well-known/unbrowse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unbrowse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unbrowse-ai/hosts/unbrowse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unbrowse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unbrowse-ai/vendors/unbrowse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unbrowse-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://unbrowse.ai/security
- group: start
  title: ''
  type: Login
  url: https://blog.unbrowse.ai/login
- group: auth
  href: https://artifacts.apis.io/unbrowse-ai/scopes/unbrowse-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unbrowse-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/unbrowse-ai/security/unbrowse-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unbrowse-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unbrowse-ai/security/unbrowse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unbrowse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unbrowse.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unbrowse.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://unbrowse.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://unbrowse.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://unbrowse.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://unbrowse.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unbrowse-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unbrowse.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unbrowse.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/unbrowse-ai/terms/unbrowse-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unbrowse-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unbrowse-ai/privacy/unbrowse-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unbrowse-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unbrowse-ai/eligibility/unbrowse-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unbrowse-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unbrowse-ai/ai-preferences/unbrowse-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unbrowse-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unbrowse-ai/data-license/unbrowse-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unbrowse-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/unbrowse
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/directory-unbrowse-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/skill-bundle-fabric
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/redfin-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/google-news-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/career-site-jobs-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/youtube-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/zillow-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/amazon-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/open-scrapers
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/airbnb-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/craigslist-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/medium-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/pinterest-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/unbrowse-oc
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/collective-learning
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/sites
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unbrowse-ai/unbrowse-openclaw
created: '2026-10-30'
description: Unbrowse AI is a platform that enables developers to connect AI agents to a wide range of external services and data sources through a unified API. By providing a simple interface for browsing, searching, and interacting with web content, databases, and third‑party APIs, Unbrowse AI helps accelerate the creation of intelligent applications. The service offers tools for developers to integrate browsing capabilities, manage connections, and leverage AI‑driven automation across domains such as e‑commerce, travel, and knowledge retrieval. It aims to simplify the complexity of web interaction for AI models, delivering a robust, scalable solution for modern AI‑powered workflows.
image: https://unbrowse.ai/og.jpg
json_schemas:
- name: EgressResponse
  property_count: 5
  slug: unbrowse-ai-egress-response
- name: Object
  property_count: 0
  slug: unbrowse-ai-object
- name: RunRequest
  property_count: 10
  slug: unbrowse-ai-run-request
- name: Run
  property_count: 9
  slug: unbrowse-ai-run
- name: SessionReuse
  property_count: 7
  slug: unbrowse-ai-session-reuse
- name: Sharing
  property_count: 7
  slug: unbrowse-ai-sharing
- name: ToolScope
  property_count: 7
  slug: unbrowse-ai-tool-scope
jsonld:
- class_count: 10
  name: Unbrowse Ai Context
  property_count: 48
  slug: unbrowse-ai-context
layout: provider
modified: '2026-10-30'
name: unbrowse-ai
nav: Providers
network: true
overview: 'unbrowse-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Apps & tools API, Capabilities API, and 11 more. Tagged areas include AI Agents and Developer Tools.


  The unbrowse-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  unbrowse-ai''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 50 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: unbrowse-ai API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: unbrowse-ai-rules
scopes:
- name: unbrowse-ai Scopes
  scope_count: 1
  slug: unbrowse-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.32
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/unbrowse-ai/unbrowse-ai-2026-11-03T145410.png
security:
- kind: authentication
  name: unbrowse-ai Authentication
  slug: unbrowse-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: unbrowse-ai Domain Security
  slug: unbrowse-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: unbrowse-ai Vulnerability Disclosure
  slug: unbrowse-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: unbrowse-ai-connect-and-call
  slug: unbrowse-ai-connect-and-call
  url: https://artifacts.apis.io/unbrowse-ai/skills/unbrowse-ai-connect-and-call.md
- name: unbrowse-ai-manage-cookies
  slug: unbrowse-ai-manage-cookies
  url: https://artifacts.apis.io/unbrowse-ai/skills/unbrowse-ai-manage-cookies.md
- name: unbrowse-ai-manage-scopes
  slug: unbrowse-ai-manage-scopes
  url: https://artifacts.apis.io/unbrowse-ai/skills/unbrowse-ai-manage-scopes.md
- name: unbrowse-ai-run-task
  slug: unbrowse-ai-run-task
  url: https://artifacts.apis.io/unbrowse-ai/skills/unbrowse-ai-run-task.md
- name: unbrowse-ai-save-and-list-logins
  slug: unbrowse-ai-save-and-list-logins
  url: https://artifacts.apis.io/unbrowse-ai/skills/unbrowse-ai-save-and-list-logins.md
slug: unbrowse-ai
tags:
- AI Agents
- Developer Tools
website: https://unbrowse.ai/
---
