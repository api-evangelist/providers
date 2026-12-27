---
access_model:
  confidence: medium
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Govly Agentic Access
  operation_count: 57
  slug: govly-agentic-access
  summary_line: 57 operations · 23 acting
api_count: 1
apis:
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Search and inspect awarded government contracts.
  name: Govly Awards API
  phrasing_intents:
  - id: show_award
    intent: Get a single awarded contract
    question: How do I see the transactions, sub-awards and contacts for one awarded contract?
  - id: search_awards
    intent: Search awarded government contracts
    question: Which government contracts did a particular vendor win?
  phrasing_ops: 2
  slug: govly-awards-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Read document representations and request temporary original-file downloads.
  name: Govly Documents API
  phrasing_intents:
  - id: document_read
    intent: Read a bounded portion of a document
    question: Can I read a page range of a document without extracting it?
  - id: document_download
    intent: Download a document's original file
    question: How do I download the original file behind a document?
  phrasing_ops: 2
  slug: govly-documents-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Follow opportunities and related workspace activity.
  name: Govly Follows API
  phrasing_intents:
  - id: follow_entity
    intent: Follow an opportunity, award or contact
    question: How do I get notified when an opportunity I'm tracking changes?
  - id: unfollow_entity
    intent: Stop following an opportunity, award or contact
    question: How do I stop tracking an opportunity I no longer care about?
  phrasing_ops: 2
  slug: govly-follows-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Read and triage the authenticated user's matched inbox items.
  name: Govly Inbox API
  phrasing_intents:
  - id: list_inbox_views
    intent: List saved inbox views
    question: Which saved views can I search my inbox items with?
  - id: list_inbox_items
    intent: List active inbox items
    question: What matches and saved-search results are in my inbox right now?
  - id: search_inbox_items
    intent: Search inbox items
    question: How do I search my inbox for opportunities by keyword?
  - id: show_inbox_item
    intent: Show an inbox item
    question: What does a specific inbox item contain?
  - id: accept_inbox_item
    intent: Follow an opportunity or award
    question: How do I follow an opportunity or award from my inbox?
  - id: dismiss_inbox_item
    intent: Dismiss an inbox item
    question: How do I dismiss an item I'm not interested in?
  - id: decline_inbox_item
    intent: Mark an inbox item as a bad fit
    question: How do I reject an opportunity as a bad fit?
  - id: restore_inbox_item
    intent: Restore a dismissed or declined item
    question: How do I bring back an item I dismissed by mistake?
  phrasing_ops: 8
  slug: govly-inbox-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Search, fetch, and inspect Govly opportunity records.
  name: Govly Opportunities API
  phrasing_intents:
  - id: fetch_opportunities
    intent: Get opportunities by ID
    question: How do I fetch several opportunities at once by their IDs?
  - id: show_opportunity
    intent: Get one opportunity
    question: What are the details of a single opportunity?
  - id: search_opportunities
    intent: Search opportunities
    question: How do I find federal opportunities posted after a certain date?
  - id: mark_opportunity_not_interested
    intent: Mark an opportunity not interested
    question: How do I dismiss an opportunity I'm not interested in?
  - id: undo_opportunity_not_interested
    intent: Undo a not-interested mark
    question: How do I undo a not-interested mark on an opportunity?
  phrasing_ops: 5
  slug: govly-opportunities-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Inspect quote submission requirements, submit quotes, and poll submission status.
  name: Govly Quote Submissions API
  phrasing_intents:
  - id: get_quote_submission_requirements
    intent: Check quote submission requirements
    question: What does my workspace need to submit a quote to a destination?
  - id: list_quote_submissions
    intent: List quote submissions for a workspace
    question: Which quotes have I submitted in this workspace?
  - id: create_quote_submission
    intent: Submit a quote to a destination
    question: How do I submit a quote to a destination for an opportunity?
  - id: show_quote_submission
    intent: Check a quote submission's status
    question: Has my submitted quote been accepted or rejected?
  phrasing_ops: 4
  slug: govly-quote-submissions-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: List saved opportunity searches and cached matches.
  name: Govly Saved Searches API
  phrasing_intents:
  - id: list_award_saved_searches
    intent: List saved award searches
    question: Which saved searches of past awards have I saved?
  - id: create_award_saved_search
    intent: Save a search of past awards
    question: How do I save a search of past awards so I can run it again?
  - id: show_award_saved_search
    intent: Show a saved award search
    question: What criteria are stored in one of my saved award searches?
  - id: update_award_saved_search
    intent: Change a saved award search
    question: How do I change the amount range on a saved award search?
  - id: execute_award_saved_search
    intent: Run a saved award search live
    question: How do I run a saved award search against the live award index?
  - id: list_opportunity_saved_searches
    intent: List saved opportunity searches
    question: Which saved searches of upcoming opportunities have I saved?
  - id: create_opportunity_saved_search
    intent: Save a search of upcoming opportunities
    question: How do I save a search of upcoming opportunities so I get matches?
  - id: show_opportunity_saved_search
    intent: Show a saved opportunity search
    question: What criteria are stored in one of my saved opportunity searches?
  phrasing_ops: 10
  slug: govly-saved-searches-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: List and upload workspace attachments.
  name: Govly Workspace Attachments API
  phrasing_intents:
  - id: list_workspace_attachments
    intent: List attachments in a workspace
    question: What files have been attached to a workspace?
  - id: upload_workspace_attachments
    intent: Upload files to a workspace
    question: How do I attach files to a workspace?
  phrasing_ops: 2
  slug: govly-workspace-attachments-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Post comments to workspaces.
  name: Govly Workspace Comments API
  phrasing_intents:
  - id: create_workspace_comment
    intent: Post a Markdown comment to a workspace
    question: How do I leave a Markdown comment on a workspace?
  phrasing_ops: 1
  slug: govly-workspace-comments-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Add users and teams to workspaces.
  name: Govly Workspace Members API
  phrasing_intents:
  - id: add_workspace_member
    intent: Add a user or team to a workspace
    question: How do I invite a colleague into a workspace?
  - id: remove_workspace_member
    intent: Remove a user or team from a workspace
    question: How do I take someone out of a workspace?
  phrasing_ops: 2
  slug: govly-workspace-members-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Create, update, and inspect opportunity workspaces.
  name: Govly Workspaces API
  phrasing_intents:
  - id: list_workspaces
    intent: List workspaces associated with an entity
    question: Which workspaces belong to a given organization or opportunity?
  - id: create_workspace
    intent: Create a workspace
    question: How do I create a workspace for an opportunity?
  - id: search_workspaces
    intent: Search active workspaces
    question: Which open workspaces are tied to a given opportunity?
  - id: show_workspace
    intent: Show a workspace
    question: What are the details of one workspace?
  - id: update_workspace
    intent: Update a workspace
    question: How do I rename a workspace?
  phrasing_ops: 5
  slug: govly-workspaces-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Search and inspect government points of contact.
  name: Govly Contacts API
  phrasing_intents:
  - id: show_contact
    intent: Look up a government contact
    question: How do I get a contact's email and phone?
  - id: search_contacts
    intent: Search government contacts
    question: How do I find a government contact by title or vendor?
  phrasing_ops: 2
  slug: govly-contacts-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: List, create, rename, recolor, and delete the organization's labels.
  name: Govly Organization Labels API
  phrasing_intents:
  - id: list_organization_labels
    intent: List organization labels
    question: What labels are defined in my organization?
  - id: create_organization_label
    intent: Create an organization label
    question: How do I add a new label to our organization?
  - id: update_organization_label
    intent: Rename, recolor or redescribe a label
    question: Can I change an existing organization label's color?
  - id: delete_organization_label
    intent: Delete an organization label
    question: How do I remove a label from our organization?
  phrasing_ops: 4
  slug: govly-organization-labels-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Discover the members of your organization and their account status.
  name: Govly Organization Users API
  phrasing_intents:
  - id: list_organization_users
    intent: List users in my organization
    question: Who are the people in my organization?
  phrasing_ops: 1
  slug: govly-organization-users-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Resolve place names to canonical Govly Place ids.
  name: Govly Places API
  phrasing_intents:
  - id: search_places
    intent: Resolve a place name to a canonical id
    question: How do I turn a place name like Redstone Arsenal into a canonical place id?
  - id: list_places
    intent: List every place of a category within a jurisdiction
    question: How do I get every county in California as place ids?
  phrasing_ops: 2
  slug: govly-places-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: List government contract price lists and search their line items.
  name: Govly Product Catalogs API
  phrasing_intents:
  - id: list_product_catalogs
    intent: List public product catalogs
    question: Which government contract price lists are available to search?
  - id: search_product_catalog
    intent: Search government product catalogs for pricing
    question: What is the negotiated price of a part across government contracts?
  phrasing_ops: 2
  slug: govly-product-catalogs-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Share opportunities, awards, and contacts with colleagues by email.
  name: Govly Shares API
  phrasing_intents:
  - id: share_entity
    intent: Email an opportunity, award or contact to recipients
    question: How do I email a contract opportunity to a colleague?
  phrasing_ops: 1
  slug: govly-shares-api
- baseURL: https://app.govly.com
  baseurl_source: declared
  description: Search clustered procurement and market intelligence signals.
  name: Govly Signals API
  phrasing_intents:
  - id: show_signal
    intent: Get one signal cluster
    question: How do I see the details of a single procurement signal cluster?
  - id: search_signals
    intent: Search procurement and market signals
    question: Can I find procurement signals about a specific topic?
  phrasing_ops: 2
  slug: govly-signals-api
artifact_total: 42
asyncapis:
- description: ''
  name: Govly Webhooks
  slug: govly-webhooks
collections:
- collection_type: open
  name: Govly Tools API (Alpha) Awards API
  slug: open-govly-awards-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Documents API
  slug: open-govly-documents-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Follows API
  slug: open-govly-follows-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Inbox API
  slug: open-govly-inbox-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Opportunities API
  slug: open-govly-opportunities-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Quote Submissions API
  slug: open-govly-quote-submissions-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Saved Searches API
  slug: open-govly-saved-searches-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Workspace Attachments API
  slug: open-govly-workspace-attachments-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Workspace Comments API
  slug: open-govly-workspace-comments-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Workspace Members API
  slug: open-govly-workspace-members-api
- collection_type: open
  name: Govly Tools API (Alpha) Awards Workspaces API
  slug: open-govly-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/govly/plans/govly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govly-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/govly/capabilities/govly-capability-edges.yml
  title: Govly Business Capability Map
  type: CapabilityMap
  url: capabilities/govly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/govly/agentic-access/govly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/govly/security/govly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/govly/authentication/govly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/govly-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.govly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.govly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.govly.com/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.govly.com/api-reference/tools-v1/opportunities/search-opportunities
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.govly.com/getting-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.govly.com/blog
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/govly/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.govly.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govly.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.govly.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.govly.com
- group: auth
  title: ''
  type: Compliance
  url: https://docs.govly.com/enterprise/security
- group: agent
  href: https://artifacts.apis.io/govly/mcp/govly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/govly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/govly/llms/govly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govly-llms.txt
- group: design
  href: https://artifacts.apis.io/govly/asyncapi/govly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/govly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/govly/conventions/govly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/govly-conventions.yml
- group: design
  href: https://artifacts.apis.io/govly/errors/govly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govly/lifecycle/govly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/govly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/govly/conformance/govly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govly-conformance.yml
- group: design
  href: https://artifacts.apis.io/govly/data-model/govly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govly-data-model.yml
- group: other
  href: https://artifacts.apis.io/govly/overlays/govly-tools-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/govly-tools-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/govly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/govly/terms/govly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/govly/privacy/govly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/govly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/govly/compliance/govly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/govly-compliance.yml
- group: other
  href: https://artifacts.apis.io/govly/eligibility/govly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/govly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/govly/ai-preferences/govly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/govly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/govly/data-license/govly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/govly-data-license.yml
created: '2026-07-17'
description: Govly is an AI-powered market network for government contractors — primes, OEMs, VARs, and distributors — that ingests, parses, and analyzes federal and SLED (state, local, education) procurement data to surface RFQ/RFI opportunities and contract awards across 40+ federal contract vehicles and state/local procurement portals. The platform provides pipeline building, award tracking, competitor intelligence, AI matching agents, shared opportunity workspaces, and quote submission automation. Govly exposes an enterprise Tools API (agent- and automation-oriented, REST/JSON over HTTPS with API-key auth), a hosted MCP server for AI clients, webhooks for real-time opportunity and workspace events, and CRM integrations (Salesforce, HubSpot). Govly is SOC 2 Type I and CMMC compliant, hosted on AWS in the USA, and backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Govly Finops
  primary_unit: ''
  service_category: ''
  slug: govly-finops
  template: true
image: https://cdn.prod.website-files.com/65f9f755792648d187d6d0dd/69e7b31d3d986500bd367ba0_webclip-256.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.govly.com over HTTP; 7 tools listed.
  name: Govly MCP Server
  slug: govly
modified: '2026-07-19'
name: Govly
nav: Providers
network: true
overview: 'Govly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Awards API, Documents API, Follows API, and 15 more. Tagged areas include Company, Government, Public Sector, Procurement, and Government Contracting.


  The Govly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Govly''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 27 more developer resources.'
plans:
- name: Govly Plans Pricing
  plan_count: 2
  slug: govly-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Govly API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: govly-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 13.3
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.27
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 64.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/govly/govly-2026-07-25T220138.png
security:
- kind: authentication
  name: Govly Authentication
  slug: govly-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Govly Domain Security
  slug: govly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Govly Trust Center
  slug: govly-trust-center
  summary_line: SOC 2 Type I, CMMC Level 1, CMMC Level 2
skill_count: 4
skills:
- name: Find and track a government opportunity
  slug: govly-find-and-track-opportunity
  url: https://artifacts.apis.io/govly/skills/govly-find-and-track-opportunity.md
- name: Research government contract awards
  slug: govly-research-awards
  url: https://artifacts.apis.io/govly/skills/govly-research-awards.md
- name: Submit a quote to a procurement portal
  slug: govly-submit-a-quote
  url: https://artifacts.apis.io/govly/skills/govly-submit-a-quote.md
- name: Triage the Govly AI-match inbox
  slug: govly-triage-inbox
  url: https://artifacts.apis.io/govly/skills/govly-triage-inbox.md
slug: govly
tags:
- Company
- Government
- Public Sector
- Procurement
- Government Contracting
- GovTech
- Market Intelligence
- Awards
- Opportunities
- Agents
website: https://www.govly.com/
---
