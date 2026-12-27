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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Phonely Agentic Access
  operation_count: 3
  slug: phonely-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Receive structured post-call event data from Phonely after each AI voice interaction completes. The Send Call Data post-call workflow action POSTs a JSON payload containing call metadata, full transcr
  name: Phonely Webhooks API
  slug: phonely-webhooks-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Agent Block List API from Phonely, for agent block list.
  name: Phonely Agent Block List API
  slug: phonely-agent-block-list-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Agent Documents API from Phonely, for agent documents.
  name: Phonely Agent Documents API
  slug: phonely-agent-documents-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Agent Generations API from Phonely, for agent generations.
  name: Phonely Agent Generations API
  slug: phonely-agent-generations-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Agent Websites API from Phonely, for agent websites.
  name: Phonely Agent Websites API
  slug: phonely-agent-websites-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Calls API from Phonely, for calls.
  name: Phonely Calls API
  slug: phonely-calls-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Duplicate Agent API from Phonely, for duplicate agent.
  name: Phonely Duplicate Agent API
  slug: phonely-duplicate-agent-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Get Agent API from Phonely, for get agent.
  name: Phonely Get Agent API
  slug: phonely-get-agent-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Get Agents API from Phonely, for get agents.
  name: Phonely Get Agents API
  slug: phonely-get-agents-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Get Call API from Phonely, for get call.
  name: Phonely Get Call API
  slug: phonely-get-call-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Get Orgs API from Phonely, for get orgs.
  name: Phonely Get Orgs API
  slug: phonely-get-orgs-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Import Number API from Phonely, for import number.
  name: Phonely Import Number API
  slug: phonely-import-number-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The List Voices API from Phonely, for list voices.
  name: Phonely List Voices API
  slug: phonely-list-voices-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Report Call Error API from Phonely, for report call error.
  name: Phonely Report Call Error API
  slug: phonely-report-call-error-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: The Update Agent API from Phonely, for update agent.
  name: Phonely Update Agent API
  slug: phonely-update-agent-api
- baseURL: https://app.phonely.ai/api
  baseurl_source: declared
  description: Retrieve and update Phonely voice agents.
  name: Phonely Agents API
  slug: phonely-agents-api
artifact_total: 73
asyncapis:
- description: Phonely delivers post-call event data to any HTTPS endpoint configured via the "Send Call Data" post-call action in the workflow builder. The event is delivered as an HTTP POST with a JSON body contai
  name: Phonely Webhooks
  slug: phonely-webhooks-asyncapi
collections:
- collection_type: open
  name: Phonely Agents API
  slug: open-phonely-agents-api
common:
- group: design
  href: https://artifacts.apis.io/phonely/conventions/phonely-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/phonely-conventions.yml
- group: build
  href: https://artifacts.apis.io/phonely/packages/phonely-packages.yml
  title: ''
  type: SDKs
  url: packages/phonely-packages.yml
- group: build
  href: https://artifacts.apis.io/phonely/packages/phonely-packages.yml
  title: ''
  type: Packages
  url: packages/phonely-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phonely.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phonely.ai/privacy-policy
- group: design
  href: https://artifacts.apis.io/phonely/rules/phonely-rules.yml
  title: ''
  type: Spectral
  url: rules/phonely-rules.yml
- group: design
  href: https://artifacts.apis.io/phonely/rules/phonely-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/phonely-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/phonely/rules/phonely-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/phonely-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/phonely/vocabulary/phonely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phonely-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phonely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phonely/asyncapi/phonely-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/phonely-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/phonely/data-model/phonely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phonely-data-model.yml
- group: operate
  href: https://artifacts.apis.io/phonely/changelog/phonely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phonely-changelog.yml
- group: design
  href: https://artifacts.apis.io/phonely/conventions/phonely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phonely-conventions.yml
- group: design
  href: https://artifacts.apis.io/phonely/errors/phonely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phonely-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phonely/conformance/phonely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phonely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phonely/llms/phonely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phonely-llms.txt
- group: other
  href: https://artifacts.apis.io/phonely/a2a/phonely-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phonely-a2a.yml
- group: agent
  href: https://artifacts.apis.io/phonely/well-known/phonely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phonely-well-known.yml
- group: other
  href: https://artifacts.apis.io/phonely/hosts/phonely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phonely-hosts.yml
- group: build
  href: https://artifacts.apis.io/phonely/integrations/phonely-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/phonely-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phonely/vendors/phonely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phonely-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.phonely.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.phonely.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.phonely.ai/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.phonely.ai/api-reference/v1/overview
- group: company
  title: ''
  type: Website
  url: https://www.phonely.ai/
- group: agent
  href: https://artifacts.apis.io/phonely/agentic-access/phonely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phonely-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/phonely/security/phonely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phonely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/phonely/authentication/phonely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phonely-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.phonely.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phonely.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phonely.ai/get-started/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.phonely.ai/get-started/quick-start
- group: docs
  title: Developer Platform
  type: Documentation
  url: https://www.phonely.ai/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.phonely.ai/dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.phonely.ai/blogs
- group: start
  title: Phonely App
  type: Signup
  url: https://app.phonely.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phonely-ai
- group: other
  title: Phonely + Twilio Case Study
  type: Customers
  url: https://customers.twilio.com/en-us/phonely
- group: commercial
  title: Plans
  type: Plans
  url: https://www.phonely.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/phonely/plans/phonely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phonely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/phonely/rate-limits/phonely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phonely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phonely/finops/phonely-finops.yml
  title: ''
  type: FinOps
  url: finops/phonely-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Docs site renders via JavaScript and the OpenAPI spec could not be linked in the YAML without breaking structure.
  evidence:
  - status: 200
    url: https://docs.phonely.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: Phonely is an AI voice agent platform that answers business phone calls in real time with large-language-model-powered conversation, sub-400ms response latency, 1,000+ voices across 100+ languages, and fine-tuned industry models for healthcare, finance, real estate, and insurance. The platform exposes a REST API at app.phonely.ai/api for agent management and a post-call webhook that delivers structured JSON (transcript, summary, sentiment, action items, recording URL) to any HTTPS endpoint after each call. Prebuilt integrations cover Google Calendar, Salesforce, HubSpot, Five9, Zapier, Outlook, Slack, and Gmail; the visual workflow builder also supports importing arbitrary REST APIs from a curl command. Pricing is usage-based with Free, Starter ($50/mo), Pro ($150/mo), and Enterprise tiers — minutes-included plus per-minute overage rather than per-agent seats. The platform is SOC 2, HIPAA, GDPR, CCPA, and PCI compliant.
examples:
- key_count: 2
  name: Phonely Get Agent Example
  slug: phonely-get-agent-example
- key_count: 2
  name: Phonely Get Agents Example
  slug: phonely-get-agents-example
- key_count: 28
  name: Phonely Post Call Event Example
  slug: phonely-post-call-event-example
- key_count: 2
  name: Phonely Update Agent Example
  slug: phonely-update-agent-example
features:
- AI voice agents that answer business phone calls in real time with sub-400ms response latency on dedicated infrastructure
- 1,000+ voices across 100+ languages with voice cloning
- Fine-tuned industry models for healthcare, finance, real estate, insurance, and home services
- Visual workflow builder with API Request blocks for arbitrary REST integrations
- Prebuilt one-click integrations with Google Calendar, Salesforce, HubSpot, Five9, Zapier, Outlook, Slack, Gmail
- Outbound calling campaigns for lead capture, qualification, and follow-up
- SMS conversational AI (Pro plan and above)
- Real-time appointment booking and CRM updates
- Call transcription, AI summaries, sentiment analysis, key points, and action items
- Post-call webhooks delivering structured JSON to any HTTPS endpoint
- A/B testing across agent configurations
- Frontend REST API for agent management with X-Authorization API key auth
- Spam filtering on inbound calls
- SIP trunking on Enterprise plans
- HIPAA, SOC 2, GDPR, CCPA, and PCI compliance
- Usage-based pricing with no per-agent fees — pay only for active AI call time
- 10,000+ customers handling 100,000+ daily calls (per company claims)
- Positioned against Bland AI, Retell AI, Vapi, and Dialora as a contact-center alternative
finops:
- has_sources: true
  method: generated
  name: Phonely Finops
  primary_unit: minute
  service_category: AI and Machine Learning
  slug: phonely-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phonely.png
integrations:
- Google Calendar (one-click)
- Outlook (one-click)
- Gmail (one-click)
- Slack (one-click)
- Salesforce CRM (one-click)
- HubSpot CRM (one-click)
- Five9 contact center (one-click)
- Zapier (one-click)
- Twilio (SIP trunking and number provisioning, enterprise)
- Any REST API via the visual workflow builder "API Request" block (curl import)
json_schemas:
- name: Phonely Agent
  property_count: 0
  slug: phonely-agent
- name: Phonely Post-Call Event
  property_count: 28
  slug: phonely-post-call-event
jsonld:
- class_count: 0
  name: Phonely Context
  property_count: 3
  slug: phonely-context
layout: provider
modified: '2026-05-24'
name: Phonely
nav: Providers
network: true
overview: 'Phonely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Webhooks API, Agent Block List API, Agent Documents API, and 13 more. Tagged areas include Artificial Intelligence, Voice AI, Voice Agents, Conversational AI, and Telephony.


  The Phonely catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Phonely''s developer surface includes changelog, support, pricing, API reference, authentication, developer portal, documentation, and 37 more developer resources.'
plans:
- name: Phonely Plans Pricing
  plan_count: 4
  slug: phonely-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Phonely Rate Limits
  slug: phonely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Phonely — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: phonely-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Phonely — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: phonely-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Phonely API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 3
  slug: phonely-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 20.4
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.66
  coverage:
    artifact_dirs: 36
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 64.5
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/phonely/phonely-2026-06-20T191652.png
security:
- kind: authentication
  name: Phonely Authentication
  slug: phonely-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Phonely Domain Security
  slug: phonely-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: phonely-retrieve-and-update-agent
  slug: phonely-retrieve-and-update-agent
  url: https://artifacts.apis.io/phonely/skills/phonely-retrieve-and-update-agent.md
slug: phonely
tags:
- Artificial Intelligence
- Voice AI
- Voice Agents
- Conversational AI
- Telephony
- Phone
- Call Center
- Contact Center
- SMS
- Webhook
- Workflow Automation
- Scheduling
- CRM
use_cases:
- Healthcare appointment scheduling and intake with HIPAA BAA
- Insurance claim intake and qualification
- Contact center / call center automation for SMBs
- Legal intake and lead qualification
- Real estate lead capture and showing scheduling
- Home services dispatch and quoting
- Payment collection and processing over the phone
- Outbound sales outreach and lead qualification campaigns
- After-hours phone answering and ticketing
- Multilingual customer support across 100+ languages
website: https://www.phonely.ai/
---
