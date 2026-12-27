---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Clozd Agentic Access
  operation_count: 12
  slug: clozd-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 3
apis:
- description: Hosted remote Model Context Protocol server exposing 19 documented read tools over Clozd win-loss data — programs, deals, responses, response summaries, transcripts, decision drivers and categories, d
  name: Clozd MCP Server
  slug: clozd-mcp-server
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs API from Clozd — 1 operation(s) for /programs.
  name: Clozd /programs API
  phrasing_intents:
  - id: get-programs-op
    intent: List data programs
    question: Which data programs are available to my organization?
  phrasing_ops: 1
  slug: clozd-programs-api
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs/:program_id/competitors API from Clozd — 1 operation(s) for /programs/:program_id/competitors.
  name: Clozd /programs/:program Id/competitors API
  phrasing_intents:
  - id: get-competitors-op
    intent: List a program's competitors
    question: Who are the competitors in a given program?
  phrasing_ops: 1
  slug: clozd-programs-program-id-competitors-api
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs/:program_id/deals API from Clozd — 1 operation(s) for /programs/:program_id/deals.
  name: Clozd /programs/:program Id/deals API
  phrasing_intents:
  - id: get-deals-op
    intent: List deals in a program
    question: What deals are in a Clozd program?
  - id: post-deals-op
    intent: Create or update program deals and participants
    question: How do I import deals and participant data into a program?
  phrasing_ops: 2
  slug: clozd-programs-program-id-deals-api
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs/:program_id/deals/:deal_id API from Clozd — 1 operation(s) for /programs/:program_id/deals/:deal_id.
  name: Clozd /programs/:program Id/deals/:deal ID API
  phrasing_intents:
  - id: get-deal-op
    intent: Get a deal with its details
    question: What are the details of a specific deal in a program?
  phrasing_ops: 1
  slug: clozd-programs-program-id-deals-deal-id-api
- baseURL: https://app.clozd.com/public-api/v1
  baseurl_source: contract
  description: The /programs/:program_id/deals/import API from Clozd — 1 operation(s) for /programs/:program_id/deals/import.
  name: Clozd /programs/:program Id/deals/import API
  phrasing_intents:
  - id: post-deals-op
    intent: Import deals and participants into a program
    question: How do I import new deals and their participants into a Clozd program?
  phrasing_ops: 1
  slug: clozd-programs-program-id-deals-import-api
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs/:program_id/touchpoints API from Clozd — 1 operation(s) for /programs/:program_id/touchpoints.
  name: Clozd /programs/:program Id/touchpoints API
  phrasing_intents:
  - id: get-touchpoints-op
    intent: List a program's touchpoints
    question: Which touchpoints exist in my Clozd program?
  - id: post-touchpoints-op
    intent: Create or update touchpoints and participants
    question: How do I import new touchpoints and participants into a program?
  phrasing_ops: 2
  slug: clozd-programs-program-id-touchpoints-api
- baseURL: https://app.clozd.com/public-api/v3
  baseurl_source: declared
  description: The /programs/:program_id/touchpoints/:touchpoint_id API from Clozd — 1 operation(s) for /programs/:program_id/touchpoints/:touchpoint_id.
  name: Clozd /programs/:program Id/touchpoints/:touchpoint ID API
  phrasing_intents:
  - id: get-touchpoint-op
    intent: Get a program touchpoint with feedback
    question: How do I see the feedback transcript for one program touchpoint?
  phrasing_ops: 1
  slug: clozd-programs-program-id-touchpoints-touchpoint-id-api
artifact_total: 32
collections:
- collection_type: open
  name: Clozd Data /programs /programs API
  slug: open-clozd-programs-api
- collection_type: open
  name: Clozd Data /programs/:program Id/competitors /programs/:program Id/competitors API
  slug: open-clozd-programs-program-id-competitors-api
- collection_type: open
  name: Clozd /programs/:program Id/deals /programs/:program Id/deals API
  slug: open-clozd-programs-program-id-deals-api
- collection_type: open
  name: Clozd /programs/:program Id/deals/:deal ID /programs/:program Id/deals/:deal ID API
  slug: open-clozd-programs-program-id-deals-deal-id-api
- collection_type: open
  name: Clozd Data /programs/:program Id/deals/import /programs/:program Id/deals/import API
  slug: open-clozd-programs-program-id-deals-import-api
- collection_type: open
  name: Clozd Data /programs/:program Id/touchpoints /programs/:program Id/touchpoints API
  slug: open-clozd-programs-program-id-touchpoints-api
- collection_type: open
  name: Clozd Data /programs/:program Id/touchpoints/:touchpoint ID /programs/:program Id/touchpoints/:touchpoint ID API
  slug: open-clozd-programs-program-id-touchpoints-touchpoint-id-api
common:
- group: other
  href: https://artifacts.apis.io/clozd/capabilities/clozd-capability-edges.yml
  title: Clozd Business Capability Map
  type: CapabilityMap
  url: capabilities/clozd-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/clozd/overlays/clozd-data-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clozd-data-api-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clozd/agentic-access/clozd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clozd-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.clozd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.clozd.com/public-api/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://help.clozd.com/hc/en-us/articles/9948957669659-API-Imports-Exports
- group: docs
  title: ''
  type: APIReference
  url: https://app.clozd.com/public-api/docs/?urls.primaryName=v3.0
- group: start
  title: ''
  type: GettingStarted
  url: https://help.clozd.com/hc/en-us/articles/9948957669659-API-Imports-Exports
- group: operate
  title: ''
  type: Support
  url: https://help.clozd.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.clozd.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.clozd.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clozd
- group: start
  title: ''
  type: SignUp
  url: https://www.clozd.com/talk-with-us
- group: start
  title: ''
  type: Login
  url: https://app.clozd.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clozd.com/privacy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clozd.com/privacy/policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.clozd.com/privacy/gdpr
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clozd.com
- group: build
  title: ''
  type: Integrations
  url: https://www.clozd.com/product/platform/software-integrations
- group: agent
  href: https://artifacts.apis.io/clozd/mcp/clozd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clozd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clozd/llms/clozd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clozd-llms.txt
- group: agent
  href: https://artifacts.apis.io/clozd/well-known/clozd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clozd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clozd/authentication/clozd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clozd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clozd/scopes/clozd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clozd-scopes.yml
- group: design
  href: https://artifacts.apis.io/clozd/conventions/clozd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clozd-conventions.yml
- group: design
  href: https://artifacts.apis.io/clozd/lifecycle/clozd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clozd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clozd/conformance/clozd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clozd-conformance.yml
- group: design
  href: https://artifacts.apis.io/clozd/errors/clozd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clozd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clozd/data-model/clozd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clozd-data-model.yml
- group: auth
  href: https://artifacts.apis.io/clozd/security/clozd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clozd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clozd/security/clozd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clozd-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/clozd/conventions/clozd-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clozd-conventions.yml
- group: agent
  href: https://artifacts.apis.io/clozd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/clozd/packages/clozd-packages.yml
  title: ''
  type: Packages
  url: packages/clozd-packages.yml
- group: commercial
  href: https://artifacts.apis.io/clozd/plans/clozd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clozd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clozd/rate-limits/clozd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clozd-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/clozd/components/clozd-components.yml
  title: ''
  type: Components
  url: components/clozd-components.yml
- group: auth
  href: https://artifacts.apis.io/clozd/security/clozd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clozd-trust-center.yml
- group: other
  href: https://artifacts.apis.io/clozd/overlays/clozd-data-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clozd-data-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clozd/overlays/clozd-data-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clozd-data-api-v3-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/clozd/terms/clozd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clozd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clozd/privacy/clozd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clozd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clozd/compliance/clozd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clozd-compliance.yml
- group: other
  href: https://artifacts.apis.io/clozd/eligibility/clozd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clozd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clozd/ai-preferences/clozd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clozd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clozd/data-license/clozd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clozd-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clozd/clozd-mcp-skills
created: '2026-08-02'
description: 'Clozd is a Lehi, Utah based decision-intelligence and win-loss analysis platform that collects structured buyer feedback — through human-led live interviews, AI-assisted Flex interviews, and autonomous Flow interviews — and turns it into decision drivers, competitor sentiment, win rates, and verbatim buyer quotes for sales, marketing, product, and customer-success teams. The platform integrates with Salesforce, HubSpot, Microsoft Dynamics, Gong, Slack, Calendly, Outlook, and Gmail, and exposes two public programmatic surfaces: the versioned Clozd Data API (v1/v2/v3) documented with OpenAPI 3.0.3 and Swagger UI at app.clozd.com for importing deals and participants and exporting programs, deals, touchpoints, responses, transcripts, and competitors; and a hosted, OAuth 2.0 protected Model Context Protocol server at mcp.clozd.com that gives Claude, ChatGPT, Cursor, Copilot, Windsurf, Antigravity, and Gemini CLI direct tool access to the same win-loss data.'
finops:
- has_sources: true
  method: derived
  name: Clozd Finops
  primary_unit: ''
  service_category: ''
  slug: clozd-finops
  template: true
image: https://cdn.prod.website-files.com/602c29edc35660e6c913f956/65a18029f28b360a5bc33674_Group%2011337.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.clozd.com over HTTP; 19 tools listed.
  name: Clozd MCP Server
  slug: clozd
modified: '2026-08-14'
name: Clozd
nav: Providers
network: true
overview: 'Clozd publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including /programs API, /programs/:program Id/competitors API, /programs/:program Id/deals API, and 5 more. Tagged areas include Win-Loss Analysis, Customer Feedback, Decision Intelligence, Sales Intelligence, and Market Research.


  The Clozd catalog on APIs.io includes 1 Spectral governance ruleset.


  Clozd''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 40 more developer resources.'
plans:
- name: Clozd Plans Pricing
  plan_count: 0
  slug: clozd-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Clozd Rate Limits
  slug: clozd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Clozd API Rules
  rule_count: 70
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 2
  slug: clozd-rules
scopes:
- name: Clozd Scopes
  scope_count: 5
  slug: clozd-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.33
  coverage:
    artifact_dirs: 40
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 57.6
    discoverability: 73.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/clozd/clozd-2026-08-07T163518.png
security:
- kind: authentication
  name: Clozd Authentication
  slug: clozd-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Clozd Domain Security
  slug: clozd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clozd Vulnerability Disclosure
  slug: clozd-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Clozd Trust Center
  slug: clozd-trust-center
  summary_line: ISO 27001, ISO 27701, SOC 2 Type II
skill_count: 6
skills:
- name: Build a competitive win-loss picture from the Clozd API
  slug: clozd-competitive-analysis
  url: https://artifacts.apis.io/clozd/skills/clozd-competitive-analysis.md
- name: Export published win-loss feedback and transcripts
  slug: clozd-export-win-loss-feedback
  url: https://artifacts.apis.io/clozd/skills/clozd-export-win-loss-feedback.md
- name: Import CRM deals and participants into Clozd
  slug: clozd-import-crm-deals
  url: https://artifacts.apis.io/clozd/skills/clozd-import-crm-deals.md
- name: Incrementally sync Clozd feedback without re-reading everything
  slug: clozd-incremental-sync
  url: https://artifacts.apis.io/clozd/skills/clozd-incremental-sync.md
- name: Query Clozd win-loss insights over the MCP server
  slug: clozd-query-insights-over-mcp
  url: https://artifacts.apis.io/clozd/skills/clozd-query-insights-over-mcp.md
- name: Import and read Clozd touchpoints (non-deal feedback)
  slug: clozd-touchpoint-feedback
  url: https://artifacts.apis.io/clozd/skills/clozd-touchpoint-feedback.md
slug: clozd
tags:
- Win-Loss Analysis
- Customer Feedback
- Decision Intelligence
- Sales Intelligence
- Market Research
- Competitive Intelligence
- Voice of Customer
- Revenue Intelligence
- Software-as-a-Service
- MCP
- Agent-Native
website: https://www.clozd.com/
---
