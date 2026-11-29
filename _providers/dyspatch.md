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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: Dyspatch Agentic Access
  operation_count: 131
  slug: dyspatch-agentic-access
  summary_line: 131 operations · 73 acting
api_count: 1
apis:
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Blocks API from Dyspatch — 6 operation(s) for blocks.
  name: Dyspatch Blocks API
  slug: dyspatch-blocks-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Customer Profiles contain JSON data that can be used for template personalization. Each profile can be associated with one or more workspaces, or none, and contains structured data content.
  name: Dyspatch Customer Profiles API
  slug: dyspatch-customer-profiles-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Drafts API
  slug: dyspatch-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Live Activity Drafts API
  slug: dyspatch-live-activity-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Live Activity Localizations API
  slug: dyspatch-live-activity-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Templates are the Live Activity templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list en
  name: Dyspatch Live Activity Templates API
  slug: dyspatch-live-activity-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Localizations API
  slug: dyspatch-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Push Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Push Drafts API
  slug: dyspatch-push-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Push Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Push Localizations API
  slug: dyspatch-push-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: 'Push Templates are the Push templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate '
  name: Dyspatch Push Templates API
  slug: dyspatch-push-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch SMS Drafts API
  slug: dyspatch-sms-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch SMS Localizations API
  slug: dyspatch-sms-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Templates are the SMS templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate th
  name: Dyspatch SMS Templates API
  slug: dyspatch-sms-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Tags are a way of categorizing your resources (template and drafts) with helpful identifying information. You can decide what tags are useful for you, managing a master list of available tags and assi
  name: Dyspatch Tags API
  slug: dyspatch-tags-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Templates are the email templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate thro
  name: Dyspatch Templates API
  slug: dyspatch-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Themes API from Dyspatch — 2 operation(s) for themes.
  name: Dyspatch Themes API
  slug: dyspatch-themes-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Voice Drafts API
  slug: dyspatch-voice-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Voice Localizations API
  slug: dyspatch-voice-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Templates are the Voice templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterat
  name: Dyspatch Voice Templates API
  slug: dyspatch-voice-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Workspaces API from Dyspatch — 2 operation(s) for workspaces.
  name: Dyspatch Workspaces API
  slug: dyspatch-workspaces-api
artifact_total: 55
asyncapis:
- description: ''
  name: Dyspatch Webhooks
  slug: dyspatch-webhooks
collections:
- collection_type: open
  name: Dyspatch Blocks API
  slug: open-dyspatch-blocks-api
- collection_type: open
  name: Dyspatch Blocks Customer Profiles API
  slug: open-dyspatch-customer-profiles-api
- collection_type: open
  name: Dyspatch Blocks Drafts API
  slug: open-dyspatch-drafts-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Drafts API
  slug: open-dyspatch-live-activity-drafts-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Localizations API
  slug: open-dyspatch-live-activity-localizations-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Templates API
  slug: open-dyspatch-live-activity-templates-api
- collection_type: open
  name: Dyspatch Blocks Localizations API
  slug: open-dyspatch-localizations-api
- collection_type: open
  name: Dyspatch Blocks Push Drafts API
  slug: open-dyspatch-push-drafts-api
- collection_type: open
  name: Dyspatch Blocks Push Localizations API
  slug: open-dyspatch-push-localizations-api
- collection_type: open
  name: Dyspatch Blocks Push Templates API
  slug: open-dyspatch-push-templates-api
- collection_type: open
  name: Dyspatch Blocks SMS Drafts API
  slug: open-dyspatch-sms-drafts-api
- collection_type: open
  name: Dyspatch Blocks SMS Localizations API
  slug: open-dyspatch-sms-localizations-api
- collection_type: open
  name: Dyspatch Blocks SMS Templates API
  slug: open-dyspatch-sms-templates-api
- collection_type: open
  name: Dyspatch Blocks Tags API
  slug: open-dyspatch-tags-api
- collection_type: open
  name: Dyspatch Blocks Templates API
  slug: open-dyspatch-templates-api
- collection_type: open
  name: Dyspatch Blocks Themes API
  slug: open-dyspatch-themes-api
- collection_type: open
  name: Dyspatch Blocks Voice Drafts API
  slug: open-dyspatch-voice-drafts-api
- collection_type: open
  name: Dyspatch Blocks Voice Localizations API
  slug: open-dyspatch-voice-localizations-api
- collection_type: open
  name: Dyspatch Blocks Voice Templates API
  slug: open-dyspatch-voice-templates-api
- collection_type: open
  name: Dyspatch Blocks Workspaces API
  slug: open-dyspatch-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/dyspatch/capabilities/dyspatch-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dyspatch-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dyspatch/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dyspatch.io/feed/
- group: company
  title: ''
  type: Website
  url: https://www.dyspatch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dyspatch.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dyspatch.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dyspatch.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dyspatch.io/administration/creating_api_keys/
- group: company
  title: ''
  type: Blog
  url: https://www.dyspatch.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dyspatch.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.dyspatch.io/
- group: start
  title: ''
  type: Login
  url: https://app.dyspatch.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.dyspatch.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dyspatch.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dyspatch.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getdyspatch
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dyspatch.io
- group: operate
  href: https://artifacts.apis.io/dyspatch/changelog/dyspatch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dyspatch-changelog.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/lifecycle/dyspatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dyspatch-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/authentication/dyspatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dyspatch-authentication.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/conventions/dyspatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dyspatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/errors/dyspatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dyspatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/data-model/dyspatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dyspatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/conformance/dyspatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dyspatch-conformance.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/overlays/dyspatch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dyspatch-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dyspatch/packages/dyspatch-packages.yml
  title: ''
  type: Packages
  url: packages/dyspatch-packages.yml
- group: build
  href: https://artifacts.apis.io/dyspatch/packages/dyspatch-packages.yml
  title: ''
  type: SDKs
  url: packages/dyspatch-packages.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/mcp/dyspatch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dyspatch-mcp.yml
- group: build
  href: https://artifacts.apis.io/dyspatch/mcp/dyspatch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dyspatch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/llms/dyspatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dyspatch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dyspatch/plans/dyspatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dyspatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dyspatch/rate-limits/dyspatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dyspatch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/asyncapi/dyspatch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dyspatch-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/well-known/dyspatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dyspatch-security.txt
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dyspatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dyspatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyspatch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/agentic-access/dyspatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dyspatch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dyspatch/terms/dyspatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dyspatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/privacy/dyspatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dyspatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/eligibility/dyspatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dyspatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dyspatch/ai-preferences/dyspatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dyspatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dyspatch/data-license/dyspatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dyspatch-data-license.yml
created: '2026-07-17'
description: Dyspatch is an email template management and production platform that lets marketing, design, and engineering teams build, collaborate on, approve, localize, and publish transactional and marketing messages without hand-coding HTML. Content is authored in DML (Dyspatch Markup Language) using a modular, no-code drag-and-drop builder with reusable blocks and themes, then published to any ESP (Salesforce, HubSpot, Braze, Marketo, and others). Dyspatch also covers SMS, push, voice, and Live Activity messages, AMP for Email, and large-scale localization across hundreds of languages. The public REST API at api.dyspatch.io exposes published templates, drafts with an approval workflow, localizations and translations, customer profiles, themes, blocks, and tags, and is versioned by date through the Accept header. Dyspatch ships official OpenAPI-generated SDKs for six languages, a published MCP server, webhooks, and Agent Skills. Dyspatch is backed by Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Dyspatch Finops
  primary_unit: subscription
  service_category: ''
  slug: dyspatch-finops
  template: false
image: https://www.dyspatch.io/wp-content/uploads/2025/04/fb-share-1.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 35 tools listed.
  name: Dyspatch MCP Server
  slug: dyspatch
modified: '2026-10-06'
name: Dyspatch
nav: Providers
network: true
overview: 'Dyspatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Blocks API, Customer Profiles API, Drafts API, and 17 more. Tagged areas include Company, Email, Email Templates, Marketing, and Messaging.


  The Dyspatch catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dyspatch''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: Dyspatch Plans Pricing
  plan_count: 3
  slug: dyspatch-plans-pricing
- name: Dyspatch Price Estimates
  plan_count: 0
  slug: dyspatch-price-estimates
random_paper: 6
rate_limits:
- limit_count: 0
  name: Dyspatch Rate Limits
  slug: dyspatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Dyspatch API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 9
  slug: dyspatch-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 20.4
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.0
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 67.3
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/dyspatch/dyspatch-2026-07-25T212608.png
security:
- kind: authentication
  name: Dyspatch Authentication
  slug: dyspatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dyspatch Domain Security
  slug: dyspatch-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Dyspatch Vulnerability Disclosure
  slug: dyspatch-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Move a Dyspatch draft through approval
  slug: dyspatch-approve-and-publish-draft
- name: email-campaign-brief-dyspatch
  slug: dyspatch-email-campaign-brief
- name: Localize a Dyspatch draft
  slug: dyspatch-localize-draft
- name: Render a published Dyspatch template
  slug: dyspatch-render-published-template
slug: dyspatch
tags:
- Company
- Email
- Email Templates
- Marketing
- Messaging
- SMS
- Push Notifications
- Localization
- Content Management
- Developer Tools
website: https://www.dyspatch.io/
---
