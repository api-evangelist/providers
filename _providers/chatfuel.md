---
access_model:
  confidence: high
  label: Self-serve signup with a 7-day free trial
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans/chatfuel-plans-pricing.yml
  - authentication/chatfuel-authentication.yml
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The only documented Chatfuel API operation as of 2026-08-13. POST https://panel.chatfuel.com/api/contacts/{automation_id}/whatsapp/ imports a batch of up to 1,000 WhatsApp phone numbers into an automa
  name: Chatfuel Contacts API
  slug: chatfuel-contacts-api
- description: HTTP API for sending any block or flow from a bot to a user via a POST request, including targeting users by attribute. Historically rate limited to 25 requests per second per bot and authenticated wi
  name: Chatfuel Broadcasting API
  slug: chatfuel-broadcasting-api
- description: HTTP API to programmatically create and modify bots and pages — create bots, clone bot content, generate role-based invite links, and bind/unbind bots to Facebook pages. Authenticated with a Bearer Da
  name: Chatfuel Dashboard API
  slug: chatfuel-dashboard-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/chatfuel/mcp/chatfuel-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/chatfuel-hosted-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.chatfuel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.chatfuel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.chatfuel.com/create-contacts-in-chatfuel-via-api-23134b06ecf8800683b6efacab24b68d
- group: start
  title: ''
  type: GettingStarted
  url: https://help.chatfuel.com/how-to-set-up-ai:-the-definitive-guide-1b934b06ecf88097b2a3dd91314c1a6b
- group: operate
  title: ''
  type: Support
  url: https://help.chatfuel.com/
- group: company
  title: ''
  type: Blog
  url: https://chatfuel.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatfuel-lab
- group: commercial
  title: ''
  type: Pricing
  url: https://chatfuel.com/pricing
- group: commercial
  href: https://artifacts.apis.io/chatfuel/plans/chatfuel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatfuel-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.chatfuel.com/
- group: start
  title: ''
  type: Login
  url: https://app.chatfuel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatfuel.com/files/TermsOfUse.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatfuel.com/privacy-policy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chatfuel.com/
- group: auth
  title: ''
  type: Compliance
  url: https://chatfuel.com/gdpr
- group: company
  title: ''
  type: Website
  url: https://chatfuel.com
- group: auth
  href: https://artifacts.apis.io/chatfuel/authentication/chatfuel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatfuel-authentication.yml
- group: operate
  href: https://artifacts.apis.io/chatfuel/rate-limits/chatfuel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatfuel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chatfuel/conventions/chatfuel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatfuel-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatfuel/lifecycle/chatfuel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatfuel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatfuel/conformance/chatfuel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatfuel-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chatfuel/security/chatfuel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatfuel-domain-security.yml
- group: build
  href: https://artifacts.apis.io/chatfuel/packages/chatfuel-packages.yml
  title: ''
  type: Packages
  url: packages/chatfuel-packages.yml
- group: design
  href: https://artifacts.apis.io/chatfuel/components/chatfuel-components.yml
  title: ''
  type: Components
  url: components/chatfuel-components.yml
- group: agent
  href: https://artifacts.apis.io/chatfuel/llms/chatfuel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatfuel-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://academy.chatfuel.com
- group: commercial
  href: https://artifacts.apis.io/chatfuel/terms/chatfuel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatfuel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatfuel/privacy/chatfuel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatfuel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatfuel/compliance/chatfuel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chatfuel-compliance.yml
- group: other
  href: https://artifacts.apis.io/chatfuel/eligibility/chatfuel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatfuel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatfuel/ai-preferences/chatfuel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatfuel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chatfuel/data-license/chatfuel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatfuel-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chatfuel-lab/wizard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chatfuel-lab/chatfuel-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chatfuel-lab/cursor-mcp-plugin
created: '2026-07-17'
description: 'Chatfuel is a no-code AI-powered chatbot and business-automation platform for conversational commerce across Meta-owned messaging channels — WhatsApp, Instagram, Facebook Messenger, TikTok, and an embeddable website chat widget. An official Meta Business Partner, Chatfuel lets teams build automated flows and Fuely AI agents that qualify leads, answer customer questions, take bookings, run re-engagement campaigns, and hand off to live agents. Its developer surface is deliberately small and has been shrinking: the single documented HTTP operation is a Contacts API on panel.chatfuel.com that imports up to 1,000 WhatsApp numbers into an automation with a Bearer account token. The older Broadcasting API (api.chatfuel.com) and Dashboard API (dashboard.chatfuel.com/api) still respond, but Chatfuel retired their documentation along with the whole docs.chatfuel.com help center during 2026, leaving no reference, no deprecation notice and no redirect. A live GraphQL gateway runs at panel.chatfuel.com/graphql
  with introspection disabled, and a Swagger route on the API host is walled behind Google SSO. Chatfuel publishes no OpenAPI, no AsyncAPI, no first-party SDK and no MCP server.'
finops:
- has_sources: true
  method: derived
  name: Chatfuel Finops
  primary_unit: message
  service_category: ''
  slug: chatfuel-finops
  template: false
image: https://chatfuel.com/favicons/apple-touch-icon.png
layout: provider
modified: '2026-08-13'
name: Chatfuel
nav: Providers
network: true
overview: 'Chatfuel is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chatbots, Conversational AI, Messaging, and Marketing Automation.


  Chatfuel''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Chatfuel Plans Pricing
  plan_count: 17
  slug: chatfuel-plans-pricing
- name: Chatfuel Price Estimates
  plan_count: 0
  slug: chatfuel-price-estimates
random_paper: 4
rate_limits:
- limit_count: 2
  name: Chatfuel Rate Limits
  slug: chatfuel-rate-limits
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 17.9
      score: 26.7
      weight: 0.15
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.0
    catalog_earned_first_party: 20.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 80.0
    operational_transparency: 38.1
  previous_composite: 41.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatfuel/chatfuel-2026-07-25T205116.png
security:
- kind: authentication
  name: Chatfuel Authentication
  slug: chatfuel-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Chatfuel Domain Security
  slug: chatfuel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: chatfuel
tags:
- Company
- Chatbots
- Conversational AI
- Messaging
- Marketing Automation
- Customer Service
- WhatsApp
- Instagram
- Facebook Messenger
- TikTok
- No-Code
- AI Agents
website: https://chatfuel.com
---
