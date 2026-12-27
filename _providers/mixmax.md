---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Mixmax Agentic Access
  operation_count: 24
  slug: mixmax-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: Contact groups you own or that are shared with you — deprecated
  name: Mixmax Contact Groups API
  phrasing_intents:
  - id: listContactGroups
    intent: List my contact groups
    question: Which contact groups have I created or been shared?
  - id: createContactGroup
    intent: Create a contact group
    question: How do I create a new contact group?
  - id: getContactGroup
    intent: Get a contact group
    question: What are the details of one contact group?
  - id: updateContactGroup
    intent: Edit a contact group
    question: How do I rename or edit a contact group?
  - id: deleteContactGroup
    intent: Delete a contact group
    question: How do I delete a contact group I no longer need?
  - id: listContactGroupMembers
    intent: List a contact group's members
    question: Who is in a particular contact group?
  - id: addContactGroupMember
    intent: Add a contact to a group
    question: How do I add a contact to an existing contact group?
  - id: removeContactGroupMember
    intent: Remove a contact from a group
    question: How do I take a contact out of a group?
  phrasing_ops: 8
  slug: mixmax-contact-groups-api
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: Mixmax Contacts (people you've emailed) — deprecated resource group
  name: Mixmax Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List my Mixmax contacts
    question: Who have I emailed through Mixmax?
  - id: createContacts
    intent: Add a new contact to Mixmax
    question: How do I add an email contact to Mixmax?
  - id: queryContacts
    intent: Search for contacts across Mixmax, Google and Salesforce
    question: Can I search contacts in Mixmax and Google at the same time?
  - id: getContact
    intent: Get a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I correct a person's email in my contacts?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove someone from my contacts?
  - id: listContactNotes
    intent: List notes on a contact
    question: What notes have I written about a particular contact?
  - id: createContactNote
    intent: Add a note to a contact
    question: How do I jot down a note about a contact?
  phrasing_ops: 10
  slug: mixmax-contacts-api
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: File requests you've sent out
  name: Mixmax File Requests API
  phrasing_intents:
  - id: listFileRequests
    intent: List file requests I've sent
    question: Which file requests have I sent out?
  phrasing_ops: 1
  slug: mixmax-file-requests-api
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: Meeting Copilot summaries and transcripts (requires mixmaxApi feature)
  name: Mixmax Meetings API
  phrasing_intents:
  - id: searchMeetingSummaries
    intent: Search meeting summaries
    question: Can I find meeting summaries where the authenticated user was the owner?
  - id: getMeetingTranscript
    intent: Get a meeting transcript
    question: How do I get the full transcript with speaker names and timestamps for a meeting?
  phrasing_ops: 2
  slug: mixmax-meetings-api
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: Sequences you have access to, and their recipients
  name: Mixmax Sequences API
  phrasing_intents:
  - id: listSequences
    intent: List email sequences
    question: Which email sequences do I have access to?
  - id: listSequenceRecipients
    intent: List activated recipients of a sequence
    question: Who has been activated on a sequence?
  phrasing_ops: 2
  slug: mixmax-sequences-api
- baseURL: https://api.mixmax.com/v1
  baseurl_source: declared
  description: Snippet tag management
  name: Mixmax Snippet Tags API
  phrasing_intents:
  - id: deleteSnippetTag
    intent: Delete a snippet tag
    question: How do I remove a snippet tag I no longer use?
  phrasing_ops: 1
  slug: mixmax-snippet-tags-api
artifact_total: 27
asyncapis:
- description: ''
  name: Mixmax Webhooks
  slug: mixmax-webhooks
collections:
- collection_type: open
  name: Mixmax REST Contact Groups API
  slug: open-mixmax-contact-groups-api
- collection_type: open
  name: Mixmax REST Contact Groups Contacts API
  slug: open-mixmax-contacts-api
- collection_type: open
  name: Mixmax REST Contact Groups File Requests API
  slug: open-mixmax-file-requests-api
- collection_type: open
  name: Mixmax REST Contact Groups Meetings API
  slug: open-mixmax-meetings-api
- collection_type: open
  name: Mixmax REST Contact Groups Sequences API
  slug: open-mixmax-sequences-api
- collection_type: open
  name: Mixmax REST Contact Groups Snippet Tags API
  slug: open-mixmax-snippet-tags-api
common:
- group: operate
  href: https://artifacts.apis.io/mixmax/rate-limits/mixmax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mixmax-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mixmax/mcp/mixmax-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mixmax-mcp.yml
- group: other
  href: https://artifacts.apis.io/mixmax/overlays/mixmax-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mixmax-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mixmax/agentic-access/mixmax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mixmax-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mixmax/security/mixmax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mixmax-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mixmax.com/security
- group: auth
  href: https://artifacts.apis.io/mixmax/security/mixmax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixmax-domain-security.yml
- group: build
  href: https://artifacts.apis.io/mixmax/packages/mixmax-packages.yml
  title: ''
  type: Packages
  url: packages/mixmax-packages.yml
- group: build
  href: https://artifacts.apis.io/mixmax/packages/mixmax-packages.yml
  title: ''
  type: SDKs
  url: packages/mixmax-packages.yml
- group: agent
  href: https://artifacts.apis.io/mixmax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mixmax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mixmax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mixmax.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mixmax.com/reference/getting-started-with-the-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mixmax.com/reference/getting-started-with-the-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mixmaxhq
- group: operate
  title: ''
  type: Support
  url: https://success.mixmax.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mixmax.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mixmax.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mixmax.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.mixmax.com/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mixmax.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mixmax.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.mixmax.com/
- group: build
  href: https://artifacts.apis.io/mixmax/mcp/mixmax-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mixmax-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mixmax/scopes/mixmax-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mixmax-scopes.yml
- group: design
  href: https://artifacts.apis.io/mixmax/asyncapi/mixmax-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mixmax-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/mixmax/plans/mixmax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mixmax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mixmax/changelog/mixmax-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mixmax-changelog.yml
- group: design
  href: https://artifacts.apis.io/mixmax/errors/mixmax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mixmax-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/mixmax/terms/mixmax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mixmax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mixmax/privacy/mixmax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mixmax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mixmax/compliance/mixmax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mixmax-compliance.yml
- group: other
  href: https://artifacts.apis.io/mixmax/eligibility/mixmax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mixmax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mixmax/ai-preferences/mixmax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mixmax-ai-preferences.yml
created: '2026-07-17'
description: Mixmax is an AI-native sales engagement and execution platform that lives inside Gmail and Outlook, helping sales, customer success, recruiting, and other relationship-driven teams run their entire customer journey without context-switching. It combines email tracking and templates, multi-channel sequences, one-click scheduling, CRM automation, engagement signals, and Meeting Copilot summaries and transcripts. Mixmax exposes a public REST API (api.mixmax.com/v1) for lightweight real-time access to contacts, contact groups, sequences and recipients, file requests, meeting summaries and transcripts, and snippet tags, authenticated with an API token, plus message integrations and Sidebar/Widget SDKs for extending the product surface. Since April 2026 Mixmax also runs a first-party remote MCP server at mcp.mixmax.com/mcp — read-only, OAuth 2.0 with PKCE against its own OpenID Connect provider, scoped meetings:read — together with six installable Claude Skills, a rule-driven incoming
  and outgoing webhook surface with a documented event catalog, and published per-tier pricing.
finops:
- has_sources: true
  method: derived
  name: Mixmax Finops
  primary_unit: user
  service_category: ''
  slug: mixmax-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixmax.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP.
  name: Mixmax MCP Server
  slug: mixmax
modified: '2026-08-13'
name: Mixmax
nav: Providers
network: true
overview: 'Mixmax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contact Groups API, Contacts API, File Requests API, and 3 more. Tagged areas include Company, Software-as-a-Service, MCP, Agents, and Webhook.


  The Mixmax catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mixmax''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Mixmax Plans Pricing
  plan_count: 8
  slug: mixmax-plans-pricing
- name: Mixmax Price Estimates
  plan_count: 0
  slug: mixmax-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: Mixmax Rate Limits
  slug: mixmax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Mixmax API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: mixmax-rules
scopes:
- name: Mixmax Scopes
  scope_count: 3
  slug: mixmax-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 15.1
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 25.5
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mixmax/mixmax-2026-08-07T183824.png
security:
- kind: authentication
  name: Mixmax Authentication
  slug: mixmax-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Mixmax Domain Security
  slug: mixmax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mixmax Trust Center
  slug: mixmax-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: List sequences and page through their recipients
  slug: mixmax-audit-sequence-recipients
  url: https://artifacts.apis.io/mixmax/skills/mixmax-audit-sequence-recipients.md
- name: Pull Mixmax meeting summaries and transcripts
  slug: mixmax-pull-meeting-intelligence
  url: https://artifacts.apis.io/mixmax/skills/mixmax-pull-meeting-intelligence.md
- name: Search and read Mixmax contacts
  slug: mixmax-search-contacts
  url: https://artifacts.apis.io/mixmax/skills/mixmax-search-contacts.md
slug: mixmax
tags:
- Company
- Software-as-a-Service
- MCP
- Agents
- Webhook
- OAuth
- Sales Engagement
- Email
- Sales
- CRM
- Productivity
- Meetings
- Sequences
- Authentication
website: https://www.mixmax.com/
---
