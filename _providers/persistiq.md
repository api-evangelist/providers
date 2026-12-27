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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: PersistIQ Agentic Access
  operation_count: 44
  slug: persistiq-agentic-access
  summary_line: 44 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Outreach campaigns
  name: PersistIQ Campaigns API
  phrasing_intents:
  - id: getV1Campaigns
    intent: List campaigns
    question: Which campaigns do I have in PersistIQ?
  - id: postV1Campaigns
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: postV1CampaignsDuplicate
    intent: Duplicate a campaign
    question: Can I copy an existing campaign to a different owner?
  - id: addLeadsToCampaign
    intent: Add leads to a campaign
    question: How do I add leads to a campaign?
  - id: removeLeadFromCampaign
    intent: Remove a lead from a campaign
    question: How do I take a lead out of a campaign?
  phrasing_ops: 5
  slug: persistiq-campaigns-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Suppressed domains
  name: PersistIQ Do Not Contact Domains API
  phrasing_intents:
  - id: listDncDomains
    intent: List Do Not Contact domains
    question: Which domains are on my Do Not Contact list?
  - id: createDncDomain
    intent: Add a Do Not Contact domain
    question: How do I stop emails going out to a whole domain?
  phrasing_ops: 2
  slug: persistiq-do-not-contact-domains-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Activity events
  name: PersistIQ Events API
  phrasing_intents:
  - id: getV1Events
    intent: List campaign events
    question: What happened in a campaign, like opens and clicks?
  phrasing_ops: 1
  slug: persistiq-events-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Lead field definitions
  name: PersistIQ Lead Fields API
  phrasing_intents:
  - id: getV1LeadFields
    intent: List lead fields
    question: What lead fields are defined for my account?
  phrasing_ops: 1
  slug: persistiq-lead-fields-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Lead status definitions
  name: PersistIQ Lead Statuses API
  phrasing_intents:
  - id: getV1LeadStatuses
    intent: List lead statuses
    question: What lead statuses can I use for my leads?
  phrasing_ops: 1
  slug: persistiq-lead-statuses-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Leads (prospects)
  name: PersistIQ Leads API
  phrasing_intents:
  - id: getV1Leads
    intent: List leads
    question: Which leads are still open or in progress?
  - id: postV1Leads
    intent: Create a lead
    question: How do I add a new prospect to my lead list?
  - id: getV1LeadsById
    intent: Get a lead by ID
    question: What are the details of a lead with a given ID?
  - id: patchV1LeadsById
    intent: Update a lead
    question: How do I change a lead's status or owner?
  - id: getLead
    intent: View a single lead
    question: What does one lead record contain?
  - id: updateLead
    intent: Replace a lead's data
    question: How do I overwrite a lead's attributes in full?
  phrasing_ops: 6
  slug: persistiq-leads-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: Company users
  name: PersistIQ Users API
  phrasing_intents:
  - id: getV1Users
    intent: List all users
    question: Who are all the users in the account?
  phrasing_ops: 1
  slug: persistiq-users-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: The Campaign Leads API from PersistIQ — 2 operation(s) for campaign leads.
  name: PersistIQ Campaign Leads API
  phrasing_intents:
  - id: getV1CampaignsByCampaignIdLeads
    intent: List leads in a campaign
    question: Which leads are in a particular campaign?
  - id: postV1CampaignsByCampaignIdLeads
    intent: Add a lead to a campaign
    question: How do I add a lead to a campaign?
  - id: deleteV1CampaignsByCampaignIdLeadsById
    intent: Remove a lead from a campaign
    question: How do I take a lead out of a campaign?
  phrasing_ops: 3
  slug: persistiq-campaign-leads-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: The DNC Domains API from PersistIQ — 1 operation(s) for dnc domains.
  name: PersistIQ DNC Domains API
  phrasing_intents:
  - id: getV1DncDomains
    intent: List do-not-contact domains
    question: Which domains are on my do-not-contact list?
  - id: postV1DncDomains
    intent: Add a do-not-contact domain
    question: How do I stop emails going to a particular domain?
  phrasing_ops: 2
  slug: persistiq-dnc-domains-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: The Replies API from PersistIQ — 1 operation(s) for replies.
  name: PersistIQ Replies API
  phrasing_intents:
  - id: getV1CampaignsByCampaignIdReplies
    intent: List replies in a campaign
    question: What replies have been sent in a campaign?
  - id: postV1CampaignsByCampaignIdReplies
    intent: Reply to an inbox message in a campaign
    question: How do I reply to an inbox message a lead sent to a campaign?
  phrasing_ops: 2
  slug: persistiq-replies-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: The Tags API from PersistIQ — 1 operation(s) for tags.
  name: PersistIQ Tags API
  phrasing_intents:
  - id: getV1Tags
    intent: List contact tags
    question: What tags are available for contacts?
  phrasing_ops: 1
  slug: persistiq-tags-api
- baseURL: https://api.persistiq.com
  baseurl_source: declared
  description: The Webhook Plugin API from PersistIQ — 1 operation(s) for webhook plugin.
  name: PersistIQ Webhook Plugin API
  phrasing_intents:
  - id: getV1WebhookPlugin
    intent: Get webhook plugin settings
    question: What webhook events and URLs are currently configured?
  - id: putV1WebhookPlugin
    intent: Update webhook plugin settings
    question: How do I send new prospect events to my own webhook URL?
  phrasing_ops: 2
  slug: persistiq-webhook-plugin-api
artifact_total: 31
asyncapis:
- description: ''
  name: Persistiq Webhooks
  slug: persistiq-webhooks
collections:
- collection_type: open
  name: PersistIQ Campaigns API
  slug: open-persistiq-campaigns-api
- collection_type: open
  name: PersistIQ Campaigns Do Not Contact Domains API
  slug: open-persistiq-do-not-contact-domains-api
- collection_type: open
  name: PersistIQ Campaigns Events API
  slug: open-persistiq-events-api
- collection_type: open
  name: PersistIQ Campaigns Lead Fields API
  slug: open-persistiq-lead-fields-api
- collection_type: open
  name: PersistIQ Campaigns Lead Statuses API
  slug: open-persistiq-lead-statuses-api
- collection_type: open
  name: PersistIQ Campaigns Leads API
  slug: open-persistiq-leads-api
- collection_type: open
  name: PersistIQ Campaigns Users API
  slug: open-persistiq-users-api
common:
- group: other
  href: https://artifacts.apis.io/persistiq/capabilities/persistiq-capability-edges.yml
  title: PersistIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/persistiq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/persistiq/skills/persistiq-handle-campaign-replies.md
  title: ''
  type: AgentSkill
  url: skills/persistiq-handle-campaign-replies.md
- group: docs
  href: https://artifacts.apis.io/persistiq/openapi/_original/persistiq-api-v1-openapi.json
  title: PersistIQ API V1 (official specification)
  type: OpenAPI
  url: openapi/_original/persistiq-api-v1-openapi.json
- group: other
  href: https://artifacts.apis.io/persistiq/overlays/persistiq-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/persistiq-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/persistiq/overlays/persistiq-api-v1-overlay.yaml
  title: Enhancements for the official specification
  type: Overlay
  url: overlays/persistiq-api-v1-overlay.yaml
- group: design
  href: https://artifacts.apis.io/persistiq/asyncapi/persistiq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/persistiq-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/persistiq/plans/persistiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/persistiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/persistiq/changelog/persistiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/persistiq-changelog.yml
- group: agent
  href: https://artifacts.apis.io/persistiq/agentic-access/persistiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/persistiq-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PersistIQ
- group: auth
  href: https://artifacts.apis.io/persistiq/security/persistiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persistiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/persistiq/authentication/persistiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/persistiq-authentication.yml
- group: design
  href: https://artifacts.apis.io/persistiq/conventions/persistiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/persistiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/persistiq/errors/persistiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/persistiq-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/persistiq/rate-limits/persistiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/persistiq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/persistiq/lifecycle/persistiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/persistiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/persistiq/conformance/persistiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/persistiq-conformance.yml
- group: design
  href: https://artifacts.apis.io/persistiq/data-model/persistiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/persistiq-data-model.yml
- group: agent
  href: https://artifacts.apis.io/persistiq/mcp/persistiq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/persistiq-mcp.yml
- group: build
  href: https://artifacts.apis.io/persistiq/packages/persistiq-packages.yml
  title: ''
  type: Packages
  url: packages/persistiq-packages.yml
- group: agent
  href: https://artifacts.apis.io/persistiq/llms/persistiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/persistiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/persistiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.persistiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.persistiq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.persistiq.com/
- group: start
  title: ''
  type: GettingStarted
  url: http://help.persistiq.com/en/articles/466972-getting-started-guide
- group: operate
  title: ''
  type: Support
  url: http://help.persistiq.com/en/
- group: build
  title: ''
  type: Integrations
  url: https://www.persistiq.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://blog.persistiq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.persistiq.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://persistiq.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://persistiq.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.persistiq.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.persistiq.com/privacy/
- group: company
  title: ''
  type: Website
  url: https://persistiq.com
- group: commercial
  href: https://artifacts.apis.io/persistiq/terms/persistiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/persistiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/persistiq/privacy/persistiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/persistiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/persistiq/eligibility/persistiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/persistiq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/persistiq/ai-preferences/persistiq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/persistiq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/persistiq/data-license/persistiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/persistiq-data-license.yml
created: '2026-07-17'
description: PersistIQ is a sales engagement platform for small teams to find new customers, start conversations, and personalize sales outreach at scale from one place. It combines prospect research (Chrome extension), multi-channel outreach (email, calls, tasks), campaign management with A/B testing, performance analytics, and CRM integrations. PersistIQ exposes a REST API (v1) for users, leads (prospects), lead statuses and fields, tags, campaigns (including duplication and inbox replies), activity events, Do Not Contact domains, and a webhook plugin carrying five events. It is specified by PersistIQ's own OpenAPI 3.0.1 document, served from the API host at /api-docs/v1/swagger.json. Authentication is a single company-wide API key sent in the x-api-key header, with page-number pagination and a documented 100 request/minute per-key rate limit.
finops:
- has_sources: true
  method: derived
  name: PersistIQ Finops
  primary_unit: ''
  service_category: ''
  slug: persistiq-finops
  template: true
image: https://persistiq.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: PersistIQ
nav: Providers
network: true
overview: 'PersistIQ publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Campaigns API, Do Not Contact Domains API, Events API, and 9 more. Tagged areas include Company, Sales Engagement, Sales, Outbound, and Email Outreach.


  The PersistIQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PersistIQ''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: PersistIQ Plans Pricing
  plan_count: 0
  slug: persistiq-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: PersistIQ Rate Limits
  slug: persistiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PersistIQ API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: persistiq-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.45
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/persistiq/persistiq-2026-08-17T081210.png
security:
- kind: authentication
  name: PersistIQ Authentication
  slug: persistiq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PersistIQ Domain Security
  slug: persistiq-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Handle campaign replies and wire up webhooks
  slug: persistiq-handle-campaign-replies
  url: https://artifacts.apis.io/persistiq/skills/persistiq-handle-campaign-replies.md
- name: Import leads and enroll them in a campaign
  slug: persistiq-import-and-enroll-leads
  url: https://artifacts.apis.io/persistiq/skills/persistiq-import-and-enroll-leads.md
- name: Manage Do Not Contact suppression
  slug: persistiq-manage-suppression
  url: https://artifacts.apis.io/persistiq/skills/persistiq-manage-suppression.md
- name: Sync lead activity and update statuses
  slug: persistiq-sync-lead-activity
  url: https://artifacts.apis.io/persistiq/skills/persistiq-sync-lead-activity.md
slug: persistiq
tags:
- Company
- Sales Engagement
- Sales
- Outbound
- Email Outreach
- CRM
- Lead Management
- Marketing
- Webhook
- SEP
website: https://persistiq.com
---
