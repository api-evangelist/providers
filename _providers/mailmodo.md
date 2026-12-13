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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: true
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-11-21'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mailmodo Agentic Access
  operation_count: 29
  slug: mailmodo-agentic-access
  summary_line: 29 operations · 21 acting
api_count: 9
apis:
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: List campaigns, fetch reports, and trigger sends to individuals or lists
  name: Mailmodo Campaigns API
  slug: mailmodo-campaigns-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Manage the named contact lists used for segmentation and campaigns
  name: Mailmodo Contact Lists API
  slug: mailmodo-contact-lists-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Add, remove, archive, unsubscribe, resubscribe, and look up contacts
  name: Mailmodo Contacts API
  slug: mailmodo-contacts-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Send custom user events into Mailmodo journeys and segments
  name: Mailmodo Events API
  slug: mailmodo-events-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: List interactive AMP email templates available on the workspace
  name: Mailmodo Templates API
  slug: mailmodo-templates-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The AddEvent API from Mailmodo — 1 operation(s) for addevent.
  name: Mailmodo Add Event API
  slug: mailmodo-addevent-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The AddToList API from Mailmodo — 2 operation(s) for addtolist.
  name: Mailmodo Add To List API
  slug: mailmodo-addtolist-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The BulktriggerCampaign API from Mailmodo — 1 operation(s) for bulktriggercampaign.
  name: Mailmodo Bulktrigger Campaign API
  slug: mailmodo-bulktriggercampaign-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetAllContactLists API from Mailmodo — 1 operation(s) for getallcontactlists.
  name: Mailmodo Get All Contact Lists API
  slug: mailmodo-getallcontactlists-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetAllTemplates API from Mailmodo — 1 operation(s) for getalltemplates.
  name: Mailmodo Get All Templates API
  slug: mailmodo-getalltemplates-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetContactDetails API from Mailmodo — 1 operation(s) for getcontactdetails.
  name: Mailmodo Get Contact Details API
  slug: mailmodo-getcontactdetails-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The Hooks API from Mailmodo — 2 operation(s) for hooks.
  name: Mailmodo Hooks API
  slug: mailmodo-hooks-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The RemoveFromList API from Mailmodo — 1 operation(s) for removefromlist.
  name: Mailmodo Remove From List API
  slug: mailmodo-removefromlist-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The TriggerCampaign API from Mailmodo — 1 operation(s) for triggercampaign.
  name: Mailmodo Trigger Campaign API
  slug: mailmodo-triggercampaign-api
artifact_total: 87
asyncapis:
- description: ''
  name: Mailmodo Webhooks
  slug: mailmodo-webhooks
collections:
- collection_type: postman
  name: Mailmodo Campaigns API
  slug: postman-mailmodo-campaigns-api
- collection_type: postman
  name: Mailmodo Campaigns Contact Lists API
  slug: postman-mailmodo-contact-lists-api
- collection_type: postman
  name: Mailmodo Campaigns Contacts API
  slug: postman-mailmodo-contacts-api
- collection_type: postman
  name: Mailmodo Campaigns Events API
  slug: postman-mailmodo-events-api
- collection_type: postman
  name: Mailmodo Campaigns Templates API
  slug: postman-mailmodo-templates-api
- collection_type: open
  name: Mailmodo Campaigns API
  slug: open-mailmodo-campaigns-api
- collection_type: open
  name: Mailmodo Campaigns Contact Lists API
  slug: open-mailmodo-contact-lists-api
- collection_type: open
  name: Mailmodo Campaigns Contacts API
  slug: open-mailmodo-contacts-api
- collection_type: open
  name: Dynamic form
  slug: open-mailmodo-dynamic-form-api
- collection_type: open
  name: Mailmodo Campaigns Events API
  slug: open-mailmodo-events-api
- collection_type: open
  name: Repeatable Block
  slug: open-mailmodo-repeatable-block-api
- collection_type: open
  name: Mailmodo Campaigns Templates API
  slug: open-mailmodo-templates-api
- collection_type: open
  name: User Journeys
  slug: open-mailmodo-user-journeys-api
- collection_type: open
  name: Mailmodo API
  slug: open-mailmodo
common:
- group: other
  href: https://artifacts.apis.io/mailmodo/capabilities/mailmodo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mailmodo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-user-journeys-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-user-journeys-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-dynamic-form-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-dynamic-form-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-repeatable-block-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-repeatable-block-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mailmodo/mailmodo-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mailmodo/mailmodo-mcp/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/mailmodo/mailmodo-mcp/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mailmodo/overview
- group: agent
  href: https://artifacts.apis.io/mailmodo/agentic-access/mailmodo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailmodo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailmodo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailmodo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/authentication/mailmodo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailmodo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mailmodo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mailmodo.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mailmodo.com/
- group: operate
  title: ''
  type: Support
  url: https://support.mailmodo.com/
- group: start
  title: ''
  type: Signup
  url: https://manage.mailmodo.com/auth/signup
- group: start
  title: ''
  type: Portal
  url: https://manage.mailmodo.com/
- group: start
  title: ''
  type: Console
  url: https://manage.mailmodo.com/app/settings/apikey
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailmodo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailmodo.com/gdpr/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailmodo.com/gdpr/privacypolicy/
- group: company
  title: ''
  type: Blog
  url: https://www.mailmodo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailmodo
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mailmodo/mailmodo-mcp
- group: design
  title: ''
  type: SpectralRules
  url: https://artifacts.apis.io/mailmodo/rules/mailmodo-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://artifacts.apis.io/mailmodo/vocabulary/mailmodo-vocabulary.yml
- group: commercial
  title: ''
  type: Plans
  url: https://artifacts.apis.io/mailmodo/plans/mailmodo-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://artifacts.apis.io/mailmodo/rate-limits/mailmodo-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://artifacts.apis.io/mailmodo/finops/mailmodo-finops.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/packages/mailmodo-packages.yml
  title: ''
  type: Packages
  url: packages/mailmodo-packages.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/packages/mailmodo-packages.yml
  title: ''
  type: SDKs
  url: packages/mailmodo-packages.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/cli/mailmodo-cli.yml
  title: ''
  type: CLI
  url: cli/mailmodo-cli.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/mcp/mailmodo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailmodo-mcp.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/mcp/mailmodo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mailmodo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/llms/mailmodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailmodo-llms.txt
- group: design
  href: https://artifacts.apis.io/mailmodo/conventions/mailmodo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailmodo-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/errors/mailmodo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailmodo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/data-model/mailmodo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailmodo-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/lifecycle/mailmodo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailmodo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailmodo.com/
- group: start
  href: https://artifacts.apis.io/mailmodo/sandbox/mailmodo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mailmodo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/conformance/mailmodo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailmodo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-trust-center.yml
  title: ''
  type: Compliance
  url: security/mailmodo-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/asyncapi/mailmodo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailmodo-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mailmodo.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mailmodo.com/developers/8e957152b6128-getting-started-with-mailmodo-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.mailmodo.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/mailmodo/overview
- group: commercial
  href: https://artifacts.apis.io/mailmodo/terms/mailmodo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailmodo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/privacy/mailmodo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailmodo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/compliance/mailmodo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailmodo-compliance.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/eligibility/mailmodo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailmodo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailmodo/ai-preferences/mailmodo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailmodo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailmodo/data-license/mailmodo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailmodo-data-license.yml
created: '2026-05-25'
description: Mailmodo is an AI-powered interactive email marketing and automation platform headquartered in Bengaluru with a presence in San Francisco. It pioneered AMP-for-Email at scale, letting brands embed forms, quizzes, polls, carousels, and calendars directly inside the inbox to drive engagement and conversions without a landing-page round-trip. The platform layers AI assistance on top of campaigns, journeys, segmentation, and analytics, and exposes a REST API for contact management, transactional sends, broadcast and bulk triggers, custom event ingestion, and campaign reporting.
examples:
- key_count: 2
  name: Mailmodo Add Contact Example
  slug: mailmodo-add-contact-example
- key_count: 2
  name: Mailmodo Add Event Example
  slug: mailmodo-add-event-example
- key_count: 2
  name: Mailmodo Trigger Campaign Example
  slug: mailmodo-trigger-campaign-example
features:
- description: Embed forms, quizzes, polls, carousels, calendars, and other interactive widgets directly inside the email so recipients act without leaving the inbox.
  name: Interactive AMP-for-Email
- description: Generate on-brand HTML/AMP templates from a prompt.
  name: AI Email Template Generator
- description: Compose multi-step journeys from natural-language descriptions.
  name: AI Automation Builder
- description: Translate plain-language audience descriptions into contact segments.
  name: AI Segment Generator
- description: Summarize and recommend next steps from campaign metrics.
  name: AI Campaign Analyzer
- description: Trigger campaigns per recipient with merge data.
  name: Transactional Email API
- description: Send a campaign to many recipients in a single API call.
  name: Bulk Campaign Trigger
- description: Hands-on deliverability service for high-volume senders.
  name: Managed Deliverability
finops:
- has_sources: true
  method: derived
  name: Mailmodo Finops
  primary_unit: 500 contacts
  service_category: ''
  slug: mailmodo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailmodo.png
integrations:
- description: Sync contacts and trigger Mailmodo campaigns from HubSpot.
  name: HubSpot
- description: CRM data sync and campaign triggers.
  name: Salesforce
- description: Ecommerce contact and order event sync.
  name: Shopify
- description: No-code automations across thousands of apps.
  name: Zapier
- description: Visual workflow automation.
  name: Make (Integromat)
- description: Customer messaging platform sync.
  name: Customer.io
- description: Cross-channel engagement platform sync.
  name: MoEngage
- description: Customer engagement platform sync.
  name: WebEngage
- description: CRM sync for SMB use cases.
  name: Zoho CRM
- description: Freshworks CRM and marketing automation sync.
  name: Freshsales / Freshmarketer
- description: Mobile-first engagement platform sync.
  name: CleverTap
- description: Booking event sync into journeys.
  name: Calendly
- description: Webinar registrant sync.
  name: Zoom
- description: Workflow automation integration.
  name: Pabbly
json_schemas:
- name: Mailmodo Campaign
  property_count: 10
  slug: mailmodo-campaign
- name: Mailmodo Contact
  property_count: 8
  slug: mailmodo-contact
- name: Mailmodo Custom Event
  property_count: 4
  slug: mailmodo-event
- name: Mailmodo Template
  property_count: 6
  slug: mailmodo-template
json_structures:
- name: Mailmodo Campaign Structure
  property_count: 0
  slug: mailmodo-campaign-structure
- name: Mailmodo Contact Structure
  property_count: 0
  slug: mailmodo-contact-structure
jsonld:
- class_count: 16
  name: Mailmodo Context
  property_count: 0
  slug: mailmodo-context
layout: provider
mcp_servers:
- description: Mailmodo ships a first-party Model Context Protocol server for its public REST API. It is available BOTH as a hosted remote endpoint an MCP client can POST to today and as a local stdio package (npx /
  name: Mailmodo MCP Server
  slug: mailmodo-mcp-server
modified: '2026-08-13'
name: Mailmodo
nav: Providers
network: true
overview: 'Mailmodo publishes 14 API contracts indexed on the [APIs.io](https://apis.io/) network, including Campaigns API, Contact Lists API, Contacts API, and 11 more. Tagged areas include Email, Interactive Email, AMP for Email, Marketing Automation, and Transactional Email.


  The Mailmodo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mailmodo''s developer surface includes authentication, documentation, API reference, support, signup flow, developer portal, developer console, and 49 more developer resources.'
plans:
- name: Mailmodo Plans Pricing
  plan_count: 3
  slug: mailmodo-plans-pricing
- name: Mailmodo Price Estimates
  plan_count: 0
  slug: mailmodo-price-estimates
random_paper: 10
rate_limits:
- limit_count: 0
  name: Mailmodo Rate Limits
  slug: mailmodo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mailmodo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mailmodo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Mailmodo API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: mailmodo-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: base
      contribution: -4.15
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.03
  coverage:
    artifact_dirs: 43
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 73.3
    developer_ergonomics: 57.1
    discoverability: 80.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  open_source:
    applies: true
    score: 25.0
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.28.1
  scored_at: '2026-11-21'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mailmodo/mailmodo-2026-06-20T184904.png
security:
- kind: authentication
  name: Mailmodo Authentication
  slug: mailmodo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mailmodo Domain Security
  slug: mailmodo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mailmodo Trust Center
  slug: mailmodo-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 6
skills:
- name: mailmodo-broadcast-campaign-to-list
  slug: mailmodo-broadcast-campaign-to-list
- name: mailmodo-campaign-reporting
  slug: mailmodo-campaign-reporting
- name: mailmodo-event-driven-journey
  slug: mailmodo-event-driven-journey
- name: mailmodo-manage-subscriptions
  slug: mailmodo-manage-subscriptions
- name: mailmodo-send-transactional-email
  slug: mailmodo-send-transactional-email
- name: mailmodo-sync-contacts
  slug: mailmodo-sync-contacts
slug: mailmodo
solutions:
- description: Cart recovery, product launches, post-purchase journeys with AMP forms.
  name: Ecommerce
- description: Onboarding, activation, NPS, and feature-adoption journeys.
  name: SaaS
- description: Interactive newsletters with embedded polls and content carousels.
  name: Media & Newsletter
- description: Managed deliverability with custom SLAs.
  name: Enterprise Marketing
tags:
- Email
- Interactive Email
- AMP for Email
- Marketing Automation
- Transactional Email
- Campaigns
- Journeys
- Customer Engagement
use_cases:
- description: Capture survey, lead, and feedback responses inline.
  name: Interactive Forms in Email
- description: Drive engagement and sales via in-email quizzes and games.
  name: Quizzes & Gamification
- description: Automate welcome, activation, and re-engagement flows.
  name: Lifecycle & Onboarding Journeys
- description: Order confirmations, receipts, password resets driven by API.
  name: Transactional & Triggered Email
- description: Send rich interactive newsletters to large contact lists.
  name: Newsletters & Broadcasts
website: https://www.mailmodo.com
---
