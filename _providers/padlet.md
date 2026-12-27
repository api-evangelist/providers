---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Padlet Agentic Access
  operation_count: 10
  slug: padlet-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The AI Recipe Boards API from Padlet — 2 operation(s) for ai recipe boards.
  name: Padlet AI Recipe Boards API
  phrasing_intents:
  - id: create-ai-recipe-board
    intent: Generate an AI recipe board
    question: Can I generate a recipe board from a natural language prompt?
  - id: get-ai-recipe-board-status
    intent: Check an AI recipe board's status
    question: Is my AI recipe board ready?
  phrasing_ops: 2
  slug: padlet-ai-recipe-boards-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Boards API from Padlet — 1 operation(s) for boards.
  name: Padlet Boards API
  phrasing_intents:
  - id: get-board-by-id
    intent: Get a Padlet board by ID
    question: How do I fetch a board's details from its ID?
  phrasing_ops: 1
  slug: padlet-boards-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Comments API from Padlet — 1 operation(s) for comments.
  name: Padlet Comments API
  phrasing_intents:
  - id: create-comment
    intent: Comment on a post
    question: How do I reply to a post on Padlet?
  phrasing_ops: 1
  slug: padlet-comments-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Organizations API from Padlet — 2 operation(s) for organizations.
  name: Padlet Organizations API
  phrasing_intents:
  - id: get-organization-by-id
    intent: Get an organization's details
    question: What are the details of an organization I administer?
  - id: get-user-info-in-org
    intent: List a user's boards in an organization
    question: Which boards does a particular user have in my organization?
  phrasing_ops: 2
  slug: padlet-organizations-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Posts API from Padlet — 2 operation(s) for posts.
  name: Padlet Posts API
  phrasing_intents:
  - id: add-post
    intent: Add a post to a board
    question: How do I add a new post to a Padlet board?
  - id: get-post-attachment-data
    intent: Get a post's attachment information
    question: How do I get the attachment details of a post?
  phrasing_ops: 2
  slug: padlet-posts-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Reactions API from Padlet — 1 operation(s) for reactions.
  name: Padlet Reactions API
  phrasing_intents:
  - id: create-reaction
    intent: React to a post
    question: How do I react to a post on Padlet?
  phrasing_ops: 1
  slug: padlet-reactions-api
- baseURL: https://api.padlet.dev/v1
  baseurl_source: declared
  description: The Users API from Padlet — 1 operation(s) for users.
  name: Padlet Users API
  phrasing_intents:
  - id: get-current-user
    intent: Get the authenticated user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: padlet-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Padlet AI Recipe Boards API
  slug: open-padlet-ai-recipe-boards-api
- collection_type: open
  name: Padlet AI Recipe Boards API
  slug: open-padlet-boards-api
- collection_type: open
  name: Padlet AI Recipe Boards Comments API
  slug: open-padlet-comments-api
- collection_type: open
  name: Padlet AI Recipe Boards Organizations API
  slug: open-padlet-organizations-api
- collection_type: open
  name: Padlet AI Recipe Boards Posts API
  slug: open-padlet-posts-api
- collection_type: open
  name: Padlet AI Recipe Boards Reactions API
  slug: open-padlet-reactions-api
- collection_type: open
  name: Padlet AI Recipe Boards Users API
  slug: open-padlet-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://padlet.com/blog
- group: auth
  href: https://artifacts.apis.io/padlet/security/padlet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/padlet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/padlet/security/padlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/padlet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/padlet/agentic-access/padlet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/padlet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/padlet/authentication/padlet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/padlet-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://padlet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.padlet.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.padlet.dev/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.padlet.dev/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.padlet.dev/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://padlet.help/
- group: commercial
  title: ''
  type: Pricing
  url: https://padlet.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://padlet.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://padlet.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.padlet.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.padlet.com
- group: agent
  href: https://artifacts.apis.io/padlet/mcp/padlet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/padlet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/padlet/llms/padlet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/padlet-llms.txt
- group: agent
  href: https://artifacts.apis.io/padlet/well-known/padlet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/padlet-well-known.yml
- group: auth
  href: https://artifacts.apis.io/padlet/well-known/padlet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/padlet-security.txt
- group: auth
  title: ''
  type: Security
  url: https://padlet.com/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/padlet/errors/padlet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/padlet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/padlet/conventions/padlet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/padlet-conventions.yml
- group: operate
  href: https://artifacts.apis.io/padlet/rate-limits/padlet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/padlet-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/padlet/data-model/padlet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/padlet-data-model.yml
- group: design
  href: https://artifacts.apis.io/padlet/conformance/padlet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/padlet-conformance.yml
- group: design
  href: https://artifacts.apis.io/padlet/lifecycle/padlet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/padlet-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/padlet/overlays/padlet-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/padlet-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/padlet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/padlet/terms/padlet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/padlet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/padlet/privacy/padlet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/padlet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/padlet/eligibility/padlet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/padlet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/padlet/data-license/padlet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/padlet-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://padlet.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Padlet is a collaborative visual platform of boards and canvases ("padlets") used across education and creative work to collect, organize, and share posts, images, links, and files. Its public REST API (api.padlet.dev, JSON:API) lets paying users read boards with their sections, posts, comments, and reactions, create posts, comments, and reactions, generate AI recipe boards, and read user and organization data — authenticated with an x-api-key header. Padlet also runs an official OAuth-protected MCP server at mcp.padlet.com for agent access.
image: https://elvis.padletcdn.com/1/atat/e_1/appBY8jxCUCf4JUUZ/tblANzywOAIDDHQsQ/recwXBCnX3ozCHYBU/fldKQAixAlmwWEnhk/0
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.padlet.com over HTTP.
  name: Padlet MCP Server
  slug: padlet-mcp-server
modified: '2026-10-06'
name: Padlet
nav: Providers
network: true
overview: 'Padlet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI Recipe Boards API, Boards API, Comments API, and 4 more. Tagged areas include Collaboration, Education, Visual Collaboration, Content, and Boards.


  The Padlet catalog on APIs.io includes 1 Spectral governance ruleset.


  Padlet''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 27 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: Padlet Rate Limits
  slug: padlet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Padlet API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: padlet-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 18.4
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.49
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 51.5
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/padlet/padlet-2026-08-07T191252.png
security:
- kind: authentication
  name: Padlet Authentication
  slug: padlet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Padlet Domain Security
  slug: padlet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Padlet Vulnerability Disclosure
  slug: padlet-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Add a post to a board and engage with it
  slug: padlet-add-post-and-engage
  url: https://artifacts.apis.io/padlet/skills/padlet-add-post-and-engage.md
- name: Generate an AI recipe board and poll its status
  slug: padlet-generate-ai-recipe-board
  url: https://artifacts.apis.io/padlet/skills/padlet-generate-ai-recipe-board.md
- name: Read a Padlet board and its posts
  slug: padlet-read-board
  url: https://artifacts.apis.io/padlet/skills/padlet-read-board.md
slug: padlet
tags:
- Collaboration
- Education
- Visual Collaboration
- Content
- Boards
- Productivity
- JSON:API
- MCP
- EdTech
website: https://padlet.com/
---
