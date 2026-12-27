---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 299
  human_in_the_loop: 6
  name: Reply.io Agentic Access
  operation_count: 476
  slug: reply-io-agentic-access
  summary_line: 476 operations · 299 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage account lists and account membership
  name: Reply.io Account Lists API
  slug: reply-io-account-lists-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage accounts (companies/organizations)
  name: Reply.io Accounts API
  slug: reply-io-accounts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage the AI prompts used to configure sequence steps, and preview the output a prompt produces
  name: Reply.io AI Prompts API
  slug: reply-io-ai-prompts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Read AI SDR insights for sequence contacts
  name: Reply.io AI SDR Insights API
  slug: reply-io-ai-sdr-insights-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Read Reply industry IDs and technology slugs used in AI SDR intent-signal configuration (typeahead)
  name: Reply.io AI SDR Intent Signals API
  slug: reply-io-ai-sdr-intent-signals-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage AI SDR knowledge bases — collections of documents, links, reply handlers, and reengagement cards that inform the agent's responses
  name: Reply.io AI SDR Knowledge Bases API
  slug: reply-io-ai-sdr-knowledge-bases-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage the standing rules that shape how the AI writes — list, read, create, partially update and delete AI learnings
  name: Reply.io AI SDR Learnings API
  slug: reply-io-ai-sdr-learnings-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage AI SDR offers — bundles of company-context inputs (ICP, pain points, value propositions, etc.) used to personalize outreach
  name: Reply.io AI SDR Offers API
  slug: reply-io-ai-sdr-offers-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Review, send, regenerate, and provide feedback on AI-generated messages awaiting human approval
  name: Reply.io AI SDR Pending Approvals API
  slug: reply-io-ai-sdr-pending-approvals-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage AI SDR playbooks — tone, voice, and style guides applied during personalized message generation
  name: Reply.io AI SDR Playbooks API
  slug: reply-io-ai-sdr-playbooks-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Read and regenerate per-contact previews of the messages a sequence will send, and provide feedback on preview messages
  name: Reply.io AI SDR Sequence Preview API
  slug: reply-io-ai-sdr-sequence-preview-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Browse the sequence structures — reusable outlines of AI SDR sequence steps — that can be applied to AI SDR sequences
  name: Reply.io AI SDR Sequence Structures API
  slug: reply-io-ai-sdr-sequence-structures-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage AI SDR sequences and their AI SDR-specific settings — create, read settings, partial update, autopilot enable/disable/force-start, approval mode, sequence structure, and playbook/knowledge-base
  name: Reply.io AI SDR Sequences API
  slug: reply-io-ai-sdr-sequences-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Trigger AI Strategist runs
  name: Reply.io AI SDR Strategist API
  slug: reply-io-ai-sdr-strategist-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Find contacts via AI-driven web search and review past searches
  name: Reply.io AI SDR Web Search API
  slug: reply-io-ai-sdr-web-search-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Create, list, edit and delete API keys, as the Settings page does
  name: Reply.io API Keys API
  slug: reply-io-api-keys-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Upload file attachments used across email templates, sequence steps, and direct emails
  name: Reply.io Attachments API
  slug: reply-io-attachments-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Track and cancel asynchronous background operations (e.g., email validation)
  name: Reply.io Background Jobs API
  slug: reply-io-background-jobs-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Subscription details and monthly active contacts usage
  name: Reply.io Billing API
  slug: reply-io-billing-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage blacklist rules for domains, emails, and email exceptions
  name: Reply.io Contact Blacklist Rules API
  slug: reply-io-contact-blacklist-rules-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Enrich contacts with emails, phone numbers, LinkedIn data, and AI-filled custom fields
  name: Reply.io Contact Enrichment API
  slug: reply-io-contact-enrichment-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Group contact lists into personal and shared folders
  name: Reply.io Contact List Folders API
  slug: reply-io-contact-list-folders-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage contact lists and contact membership
  name: Reply.io Contact Lists API
  slug: reply-io-contact-lists-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage individual contacts
  name: Reply.io Contacts API
  slug: reply-io-contacts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage custom contact fields
  name: Reply.io Custom Fields API
  slug: reply-io-custom-fields-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Send one-off outreach directly to a contact outside of any sequence — direct emails and LinkedIn connection requests, messages, InMails, and voice messages
  name: Reply.io Direct Outreach API
  slug: reply-io-direct-outreach-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Find domains available to buy for outreach
  name: Reply.io Domains API
  slug: reply-io-domains-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage email accounts used for sending and receiving
  name: Reply.io Email Accounts API
  slug: reply-io-email-accounts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage email templates and template folders
  name: Reply.io Email Templates API
  slug: reply-io-email-templates-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Estimate and schedule asynchronous email validation jobs
  name: Reply.io Email Validations API
  slug: reply-io-email-validations-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage holiday calendars for scheduling
  name: Reply.io Holiday Calendars API
  slug: reply-io-holiday-calendars-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage inbox threads — list/filter, read state, replies, category assignment, and meeting-intent flagging
  name: Reply.io Inbox API
  slug: reply-io-inbox-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage per-team inbox thread categories and assign threads to them
  name: Reply.io Inbox Categories API
  slug: reply-io-inbox-categories-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage LinkedIn accounts for outreach
  name: Reply.io LinkedIn Accounts API
  slug: reply-io-linkedin-accounts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Find new contacts via Live Data searches and read typeahead values for the Live Data / Autopilot filter sidebar
  name: Reply.io Live Data API
  slug: reply-io-live-data-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Add mailboxes to domains your team already bought, priced before you order, and reconnect them
  name: Reply.io Mailboxes API
  slug: reply-io-mailboxes-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Find pre-warmed domains on sale, with mailboxes that are already warming, and list the ones your team bought
  name: Reply.io Pre-warmed Domains API
  slug: reply-io-pre-warmed-domains-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Save reusable AI prompts and run them on contacts to fill custom fields
  name: Reply.io Prompt Actions API
  slug: reply-io-prompt-actions-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: List the domains your team bought, with their subscription, setup and renewal state, and renew them
  name: Reply.io Purchased Domains API
  slug: reply-io-purchased-domains-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Your API rate limits, your current usage and the packages that raise them
  name: Reply.io Rate Limits API
  slug: reply-io-rate-limits-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Register the contact that domain purchases are filed under
  name: Reply.io Registration API
  slug: reply-io-registration-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Generate and access performance reports across email, calls, tasks, LinkedIn, and team performance
  name: Reply.io Reports API
  slug: reply-io-reports-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage email send schedules and timing
  name: Reply.io Schedules API
  slug: reply-io-schedules-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage contacts within sequences
  name: Reply.io Sequence Contacts API
  slug: reply-io-sequence-contacts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage email accounts linked to sequences
  name: Reply.io Sequence Email Accounts API
  slug: reply-io-sequence-email-accounts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Organize sequences into folders
  name: Reply.io Sequence Folders API
  slug: reply-io-sequence-folders-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage LinkedIn accounts linked to sequences
  name: Reply.io Sequence LinkedIn Accounts API
  slug: reply-io-sequence-linkedin-accounts-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage individual steps in sequences
  name: Reply.io Sequence Steps API
  slug: reply-io-sequence-steps-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage sequence templates
  name: Reply.io Sequence Templates API
  slug: reply-io-sequence-templates-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage email automation sequences
  name: Reply.io Sequences API
  slug: reply-io-sequences-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage team and user settings
  name: Reply.io Settings API
  slug: reply-io-settings-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Raise and follow support requests with Reply's support team
  name: Reply.io Support Requests API
  slug: reply-io-support-requests-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage tasks and to-do items
  name: Reply.io Tasks API
  slug: reply-io-tasks-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Add existing users of your organization to its teams
  name: Reply.io Teams API
  slug: reply-io-teams-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Account information and authentication verification
  name: Reply.io User Account API
  slug: reply-io-user-account-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage cloned voices used for AI voice message steps
  name: Reply.io Voices API
  slug: reply-io-voices-api
- baseURL: https://api.reply.io
  baseurl_source: declared
  description: Manage webhook subscriptions and inspect delivery history
  name: Reply.io Webhooks API
  slug: reply-io-webhooks-api
artifact_total: 67
common:
- group: other
  href: https://artifacts.apis.io/reply-io/capabilities/reply-io-capability-edges.yml
  title: Reply.io Business Capability Map
  type: CapabilityMap
  url: capabilities/reply-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reply-io/agentic-access/reply-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reply-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reply-io/plans/reply-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reply-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reply-io/rules/reply-io-rules.yml
  title: ''
  type: Spectral
  url: rules/reply-io-rules.yml
- group: design
  href: https://artifacts.apis.io/reply-io/json-ld/reply-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reply-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/reply-io/vocabulary/reply-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reply-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reply-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reply-io/data-model/reply-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reply-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/reply-io/conventions/reply-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reply-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/reply-io/conventions/reply-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reply-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/reply-io/errors/reply-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reply-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reply-io/conformance/reply-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reply-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reply-io/llms/reply-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reply-io-llms.txt
- group: other
  href: https://artifacts.apis.io/reply-io/a2a/reply-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reply-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reply-io/mcp/reply-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reply-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reply-io/well-known/reply-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reply-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/reply-io/hosts/reply-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reply-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/reply-io/vendors/reply-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reply-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.reply.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reply.io/
- group: start
  title: ''
  type: SignUp
  url: https://run.reply.io/register
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reply.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reply.io/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/reply-io/authentication/reply-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reply-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reply-io/security/reply-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reply-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reply.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reply.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://reply.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://reply.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.reply.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reply.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reply.io/terms-of-service/
created: '2026-11-23'
description: Reply.io is an AI‑powered sales outreach platform that automates cold email, LinkedIn, and other prospecting channels. Founded by Oleg Bilozor, the company builds a communication suite to help businesses scale outreach with AI‑driven personalization, real‑time data, and integrated email infrastructure. The platform offers tools for agencies, white‑label solutions, and a developer hub for API access, aiming to streamline sales workflows while maintaining a personal touch.
image: https://reply.io/wp-content/uploads/OG-Image.png
jsonld:
- class_count: 120
  name: Reply Io Context
  property_count: 177
  slug: reply-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.reply.io.
  name: Reply.io MCP Server
  slug: reply-io-mcp-yml
modified: '2026-11-23'
name: Reply.io
nav: Providers
network: true
overview: 'Reply.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Account Lists API, Accounts API, AI Prompts API, and 54 more. Tagged areas include Sales, Artificial Intelligence, Outreach, Marketing, and Automation.


  The Reply.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reply.io''s developer surface includes signup flow, getting-started guide, API reference, authentication, documentation, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Reply.io Plans Pricing
  plan_count: 24
  slug: reply-io-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Reply.io API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 15
  slug: reply-io-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Reply.io Authentication
  slug: reply-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reply.io Domain Security
  slug: reply-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: reply-io-contact-crud
  slug: reply-io-contact-crud
  url: https://artifacts.apis.io/reply-io/skills/reply-io-contact-crud.md
- name: reply-io-create-assign-complete-task
  slug: reply-io-create-assign-complete-task
  url: https://artifacts.apis.io/reply-io/skills/reply-io-create-assign-complete-task.md
- name: reply-io-create-support-request-with-attachment
  slug: reply-io-create-support-request-with-attachment
  url: https://artifacts.apis.io/reply-io/skills/reply-io-create-support-request-with-attachment.md
slug: reply-io
tags:
- Sales
- Artificial Intelligence
- Outreach
- Marketing
- Automation
website: https://reply.io/
---
