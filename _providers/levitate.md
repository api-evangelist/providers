---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP) that connects Levitate to AI assistants — Claude Desktop, Claude Code, ChatGPT, Cursor, VS Code Copilot, Windsurf and any MCP-compatible HTTP client. Tools c
  name: Levitate MCP Server
  slug: levitate-mcp-server
- baseURL: https://api.levitate.ai/public/v1
  baseurl_source: declared
  description: The Companies API from Levitate — 2 operation(s) for companies.
  name: Levitate Companies API
  phrasing_intents:
  - id: GetCompanyById
    intent: Get a company by ID
    question: How do I look up a company's profile from its ID?
  - id: UpdateCompany
    intent: Update a company
    question: How do I change a company's website or logo?
  - id: DeleteCompany
    intent: Delete a company
    question: How do I permanently remove a company from my account?
  - id: ListCompanies
    intent: List companies
    question: Which companies are on my account?
  - id: CreateCompany
    intent: Create a company
    question: How do I add a new company to my account?
  phrasing_ops: 5
  slug: levitate-companies-api
- baseURL: https://api.levitate.ai/public/v1
  baseurl_source: declared
  description: The Contacts API from Levitate — 5 operation(s) for contacts.
  name: Levitate Contacts API
  phrasing_intents:
  - id: GetContactById
    intent: Get a contact's full profile
    question: How do I see the full profile of one contact by its ID?
  - id: UpdateContact
    intent: Update a contact's details
    question: How do I change a contact's job title or phone number?
  - id: ListContacts
    intent: List contacts matching filters
    question: Which contacts work at a given company?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new contact from a business card?
  - id: SearchContacts
    intent: Search contacts with a boolean filter
    question: Can I find contacts whose name contains a word and company name matches another?
  - id: ListContactKeyFacts
    intent: List a contact's key facts
    question: What are a contact's birthdays and anniversaries?
  - id: AddContactKeyFact
    intent: Add a key fact to a contact
    question: How do I add a birthday to a contact?
  - id: GetContactKeyFactById
    intent: Get one of a contact's key facts
    question: How do I read a single key fact on a contact?
  phrasing_ops: 10
  slug: levitate-contacts-api
- baseURL: https://api.levitate.ai/public/v1
  baseurl_source: declared
  description: The Notes API from Levitate — 2 operation(s) for notes.
  name: Levitate Notes API
  phrasing_intents:
  - id: GetNoteById
    intent: Get a note by ID
    question: How do I read the full text of a note from its ID?
  - id: DeleteNote
    intent: Delete a note
    question: How do I remove a note I no longer need?
  - id: ListNotes
    intent: List notes
    question: Which notes have been logged against a contact or company?
  - id: CreateNote
    intent: Log a note against contacts or companies
    question: How do I log a note against a contact or company?
  phrasing_ops: 4
  slug: levitate-notes-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/levitate/capabilities/levitate-capability-edges.yml
  title: Levitate Business Capability Map
  type: CapabilityMap
  url: capabilities/levitate-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/levitate/security/levitate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/levitate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/levitate/security/levitate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levitate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.levitate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.levitate.ai/article/735-levitate-public-api
- group: docs
  title: ''
  type: APIReference
  url: https://api.levitate.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.levitate.ai/article/322-api-keys
- group: operate
  title: ''
  type: Support
  url: https://help.levitate.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.levitate.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.levitate.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.levitate.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://login.levitate.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.levitate.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.levitate.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.levitate.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.levitate.ai/category/108-latest-releases
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.levitate.ai
- group: auth
  href: https://artifacts.apis.io/levitate/conformance/levitate-conformance.yml
  title: ''
  type: Compliance
  url: conformance/levitate-conformance.yml
- group: design
  href: https://artifacts.apis.io/levitate/conformance/levitate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/levitate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/levitate/mcp/levitate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/levitate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/levitate/authentication/levitate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/levitate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/levitate/scopes/levitate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/levitate-scopes.yml
- group: design
  href: https://artifacts.apis.io/levitate/conventions/levitate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/levitate-conventions.yml
- group: design
  href: https://artifacts.apis.io/levitate/errors/levitate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/levitate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/levitate/lifecycle/levitate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/levitate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/levitate/changelog/levitate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/levitate-changelog.yml
- group: operate
  href: https://artifacts.apis.io/levitate/rate-limits/levitate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/levitate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/levitate/plans/levitate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/levitate-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/levitate/packages/levitate-packages.yml
  title: ''
  type: Packages
  url: packages/levitate-packages.yml
- group: agent
  href: https://artifacts.apis.io/levitate/well-known/levitate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/levitate-well-known.yml
- group: design
  href: https://artifacts.apis.io/levitate/data-model/levitate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/levitate-data-model.yml
- group: agent
  href: https://artifacts.apis.io/levitate/llms/levitate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levitate-llms.txt
- group: agent
  href: https://artifacts.apis.io/levitate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/levitate/security/levitate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/levitate-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/levitate/overlays/levitate-public-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/levitate-public-v1-overlay.yaml
- group: build
  href: https://artifacts.apis.io/levitate/mcp/levitate-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/levitate-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/levitate/terms/levitate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levitate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levitate/privacy/levitate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levitate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levitate/compliance/levitate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/levitate-compliance.yml
- group: other
  href: https://artifacts.apis.io/levitate/eligibility/levitate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levitate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/levitate/ai-preferences/levitate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/levitate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/levitate/data-license/levitate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/levitate-data-license.yml
created: '2026-08-25'
description: 'Levitate is a relationship-marketing and "Happiness Platform" SaaS for relationship-based small businesses — insurance agencies, financial advisors, law firms, nonprofits, home services and faith organizations — founded in 2017 in Raleigh, North Carolina by ShareFile founder Jesse Lipson. The product combines AI-assisted personal email at scale, text messaging, social posting, surveys and event registration, review generation, meeting booking, handwritten cards, donation and opportunity boards, and website publishing, all built around a contact record that stores "key facts" (birthdays, anniversaries, hobbies) used to drive timely, personalized outreach. Levitate exposes two developer surfaces: a REST Public API (OpenAPI 3.1.1) over Contacts, Key Facts, Companies and Notes at api.levitate.ai/public/v1, authenticated with Personal API Keys or OAuth 2.0 authorization-code + PKCE bearer tokens; and a hosted, OAuth-protected remote MCP server at mcp.levitate.ai/mcp that gives AI
  assistants natural-language access to contacts, action items, donations, campaigns, opportunities, policies, notes and connected-integration data.'
finops:
- has_sources: true
  method: derived
  name: Levitate Finops
  primary_unit: ''
  service_category: ''
  slug: levitate-finops
  template: true
image: https://cdn.prod.website-files.com/645165b093e7c8d734211d5d/64ac9c0f52d7bf5e396e6261_og%20image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.levitate.ai over streamable HTTP requiring OAuth.
  name: Levitate MCP Server
  slug: levitate-mcp-server
modified: '2026-08-25'
name: Levitate
nav: Providers
network: true
overview: 'Levitate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Contacts API, Notes API, and 1 more. Tagged areas include Relationship Marketing, CRM, Email Marketing, Contacts, and Small Business.


  The Levitate catalog on APIs.io includes 1 Spectral governance ruleset.


  Levitate''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 35 more developer resources.'
plans:
- name: Levitate Plans Pricing
  plan_count: 8
  slug: levitate-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Levitate Rate Limits
  slug: levitate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Levitate API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: levitate-rules
scopes:
- name: Levitate Scopes
  scope_count: 2
  slug: levitate-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.25
      facet: regulatory
      mean: 16.6
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.37
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/levitate/levitate-2026-09-02T150252.png
security:
- kind: authentication
  name: Levitate Authentication
  slug: levitate-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Levitate Domain Security
  slug: levitate-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Levitate Vulnerability Disclosure
  slug: levitate-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Levitate Trust Center
  slug: levitate-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II
skill_count: 4
skills:
- name: levitate-connect-the-mcp-server
  slug: levitate-connect-the-mcp-server
  url: https://artifacts.apis.io/levitate/skills/levitate-connect-the-mcp-server.md
- name: levitate-log-activity-as-notes-and-key-facts
  slug: levitate-log-activity-as-notes-and-key-facts
  url: https://artifacts.apis.io/levitate/skills/levitate-log-activity-as-notes-and-key-facts.md
- name: levitate-segment-contacts-with-boolean-search
  slug: levitate-segment-contacts-with-boolean-search
  url: https://artifacts.apis.io/levitate/skills/levitate-segment-contacts-with-boolean-search.md
- name: levitate-sync-contacts-from-external-system
  slug: levitate-sync-contacts-from-external-system
  url: https://artifacts.apis.io/levitate/skills/levitate-sync-contacts-from-external-system.md
slug: levitate
tags:
- Relationship Marketing
- CRM
- Email Marketing
- Contacts
- Small Business
- Insurance
- Financial Services
- Non-Profit
- Marketing Automation
- MCP
- Agent-Native
- Software-as-a-Service
website: https://www.levitate.ai/
---
