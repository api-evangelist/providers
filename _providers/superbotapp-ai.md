---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is available at the developer portal but no machine‑readable contract was found.
  name: SuperBot API
  slug: superbot-api
- description: SuperBot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SuperBot API
  slug: superbotapp-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Superbotapp Ai Webhooks
  slug: superbotapp-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/superbotapp-ai/plans/superbotapp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superbotapp-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/rules/superbotapp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/superbotapp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/json-ld/superbotapp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superbotapp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/vocabulary/superbotapp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superbotapp-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/asyncapi/superbotapp-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superbotapp-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/data-model/superbotapp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superbotapp-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://superbotapp.ai/report-issue
- group: design
  href: https://artifacts.apis.io/superbotapp-ai/conformance/superbotapp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superbotapp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superbotapp-ai/llms/superbotapp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superbotapp-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/superbotapp-ai/well-known/superbotapp-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/superbotapp-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/superbotapp-ai/well-known/superbotapp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superbotapp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/superbotapp-ai/hosts/superbotapp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superbotapp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/superbotapp-ai/vendors/superbotapp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superbotapp-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://superbotapp.ai/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superbotapp.ai/legal/terms
- group: start
  title: ''
  type: Login
  url: https://superbotapp.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://superbotapp.ai/ai-chatbot-for/shopify
- group: auth
  href: https://artifacts.apis.io/superbotapp-ai/security/superbotapp-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superbotapp-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superbotapp-ai/security/superbotapp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superbotapp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superbotapp.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://superbotapp.ai/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://superbotapp.ai/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://superbotapp.ai/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://superbotapp.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://superbotapp.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://superbotapp.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superbotapp.ai/legal/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://superbotapp.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SuperBot provides an AI-powered customer support agent that can be embedded on websites and e‑commerce platforms. It learns from public URLs, FAQs, product data and custom knowledge bases to answer visitor questions in real time, supports handoff to human agents, offers analytics, multi‑language support, and integrates with Shopify, Wix, WordPress, Webflow, Squarespace and more. The service includes a free tier for up to 200 conversations per month and offers paid plans for higher volume and team features.
image: https://superbotapp.ai/og?title=SuperBot+%7C+Customer+Support+AI+Agent+for+Websites&description=An+AI+support+agent+that+answers+visitors+from+your+own+content+in+35+languages%2C+captures+leads+and+hands+off+to+your+team.+Free+for+200+chats+a+month.
json_schemas:
- name: GetApiZapierTriggersTriggerResponse
  property_count: 15
  slug: superbotapp-ai-get-api-zapier-triggers-trigger-response
- name: PostApiZapierActionsLeadRequest
  property_count: 7
  slug: superbotapp-ai-post-api-zapier-actions-lead-request
- name: PostApiZapierActionsTrainingAnswerRequest
  property_count: 3
  slug: superbotapp-ai-post-api-zapier-actions-training-answer-request
- name: PostApiZapierHooksRequest
  property_count: 2
  slug: superbotapp-ai-post-api-zapier-hooks-request
jsonld:
- class_count: 4
  name: Superbotapp Ai Context
  property_count: 21
  slug: superbotapp-ai-context
layout: provider
modified: '2026-11-26'
name: SuperBot
nav: Providers
network: true
overview: 'SuperBot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Chatbots, E-Commerce, and Multi-language.


  The SuperBot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SuperBot''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: SuperBot Plans Pricing
  plan_count: 3
  slug: superbotapp-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: SuperBot API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: superbotapp-ai-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    base: 40.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.2
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 42.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuperBot Domain Security
  slug: superbotapp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SuperBot Vulnerability Disclosure
  slug: superbotapp-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: superbotapp-ai
tags:
- Artificial Intelligence
- Customer Service
- Chatbots
- E-Commerce
- Multi-language
website: https://superbotapp.ai/
---
