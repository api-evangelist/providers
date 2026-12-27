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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Headless flow-execution API for iX Hello Customer v2. Starts a stateful conversational session against an authored flow, sends user turns into it, reads accumulated session variables, and terminates t
  name: iX Hello Customer v2 Universal Messaging API
  slug: ix-hello-customer-v2-universal-messaging-api
- description: Places outbound PSTN and SIP voice calls programmatically and runs an authored iX Hello flow on the call. Three result-delivery modes — synchronous (connection held to a 30 second gateway timeout), po
  name: iX Hello Customer v2 Outbound Calling API
  slug: ix-hello-customer-v2-outbound-calling-api
artifact_total: 8
asyncapis:
- description: ''
  name: Concentrix Ix Hello Webhooks
  slug: concentrix-ix-hello-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.concentrix.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ixhello.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ixhello.com/ixhc2/integrations/outbound-calling-api-user-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ixhello.com/welcome-to-ix-hello
- group: operate
  title: ''
  type: Support
  url: https://docs.ixhello.com/ixhc2/administration/support
- group: operate
  title: ''
  type: StatusPage
  url: https://ixhellosidekick.statuspage.io/
- group: agent
  href: https://artifacts.apis.io/concentrix/llms/concentrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concentrix-llms.txt
- group: agent
  href: https://artifacts.apis.io/concentrix/llms/concentrix-ixhello-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concentrix-ixhello-llms.txt
- group: agent
  href: https://artifacts.apis.io/concentrix/well-known/concentrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concentrix-well-known.yml
- group: auth
  href: https://artifacts.apis.io/concentrix/authentication/concentrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concentrix-authentication.yml
- group: design
  href: https://artifacts.apis.io/concentrix/conventions/concentrix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/concentrix-conventions.yml
- group: design
  href: https://artifacts.apis.io/concentrix/errors/concentrix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/concentrix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/concentrix/lifecycle/concentrix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/concentrix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/concentrix/rate-limits/concentrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/concentrix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/concentrix/plans/concentrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/concentrix-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/concentrix/asyncapi/concentrix-ix-hello-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/concentrix-ix-hello-webhooks.yml
- group: design
  href: https://artifacts.apis.io/concentrix/data-model/concentrix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/concentrix-data-model.yml
- group: design
  href: https://artifacts.apis.io/concentrix/components/concentrix-components.yml
  title: ''
  type: Components
  url: components/concentrix-components.yml
- group: start
  href: https://artifacts.apis.io/concentrix/sandbox/concentrix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/concentrix-sandbox.yml
- group: design
  href: https://artifacts.apis.io/concentrix/conformance/concentrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concentrix-conformance.yml
- group: auth
  href: https://artifacts.apis.io/concentrix/security/concentrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concentrix-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Concentrix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concentrix
- group: other
  title: ''
  type: Solutions
  url: https://www.concentrix.com/ix-product-suite/
- group: other
  title: ''
  type: Solutions
  url: https://www.concentrix.com/ix-hello/
- group: other
  title: ''
  type: Solutions
  url: https://www.concentrix.com/ix-hero/
- group: other
  title: ''
  type: Solutions
  url: https://www.concentrix.com/catalyst/
- group: company
  title: ''
  type: Newsroom
  url: https://www.concentrix.com/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.concentrix.com/
- group: company
  title: ''
  type: Careers
  url: https://www.concentrix.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.concentrix.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.concentrix.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concentrix.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concentrix.com/wp-content/uploads/2024/04/Concentrix-Website-Terms-of-Use.pdf
- group: start
  title: ''
  type: Login
  url: https://www.ixhello.com/
- group: company
  title: ''
  type: Blog
  url: https://www.concentrix.com/feed/
- group: commercial
  href: https://artifacts.apis.io/concentrix/terms/concentrix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concentrix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concentrix/privacy/concentrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concentrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concentrix/eligibility/concentrix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concentrix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/concentrix/ai-preferences/concentrix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/concentrix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/concentrix/data-license/concentrix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concentrix-data-license.yml
created: '2026-03-21'
description: 'Concentrix is a global technology and services company delivering customer experience management, digital transformation and technology consulting for roughly 2,000 brands. Its product line is the iX suite — iX Hello (customer- and employee-facing AI assistants), iX Hero (an agent desktop) and iX Hello Customer v2 (a flow-based conversational platform) — alongside Catalyst, its experience and engineering consultancy. iX Hello Customer v2 is the one genuinely callable surface: Concentrix publishes REST APIs on api.vnext.ixhello.com for headless flow execution, stateful conversational sessions and programmatic outbound PSTN/SIP calling, with signed webhook callbacks, documented at docs.ixhello.com. There is no OpenAPI, no SDK, no self-service signup and no published pricing — keys are issued per organization by the product team, so the API is real but sales-gated.'
finops:
- has_sources: true
  method: derived
  name: Concentrix Finops
  primary_unit: ''
  service_category: ''
  slug: concentrix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/concentrix.png
layout: provider
modified: '2026-09-05'
name: Concentrix
nav: Providers
network: true
overview: 'Concentrix is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Business Process Outsourcing, Consulting, Conversational AI, and Customer Experience.


  The Concentrix catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Concentrix''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, engineering blog, and 34 more developer resources.'
plans:
- name: Concentrix Plans Pricing
  plan_count: 0
  slug: concentrix-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Concentrix Rate Limits
  slug: concentrix-rate-limits
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 30
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concentrix/concentrix-2026-06-20T174841.png
security:
- kind: authentication
  name: Concentrix Authentication
  slug: concentrix-authentication
  summary_line: http/openIdConnect · 2 schemes
- kind: domain-security
  name: Concentrix Domain Security
  slug: concentrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: concentrix
tags:
- AI Agents
- Business Process Outsourcing
- Consulting
- Conversational AI
- Customer Experience
- Digital Transformation
- Enterprise Services
- Contact Center
- Voice
- Webhook
- Fortune 500
website: https://www.concentrix.com
---
