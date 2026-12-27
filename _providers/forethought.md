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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Forethought Agentic Access
  operation_count: 4
  slug: forethought-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 2
apis:
- baseURL: https://app.forethought.ai
  baseurl_source: spec
  description: Start and continue Solve conversations.
  name: Forethought Conversations API
  slug: forethought-conversations-api
- baseURL: https://app.forethought.ai
  baseurl_source: spec
  description: Inspect workspace-level Solve configuration.
  name: Forethought Metadata API
  slug: forethought-metadata-api
- baseURL: https://api.forethought.ai
  baseurl_source: spec
  description: Predict labels for customer-support tickets.
  name: Forethought Predictions API
  slug: forethought-predictions-api
artifact_total: 62
collections:
- collection_type: open
  name: Forethought Solve Conversations API
  slug: open-forethought-conversations-api
- collection_type: open
  name: Forethought Solve Conversations Metadata API
  slug: open-forethought-metadata-api
- collection_type: open
  name: Forethought Solve Conversations Predictions API
  slug: open-forethought-predictions-api
- collection_type: open
  name: Forethought Solve API
  slug: open-forethought-solve-api
- collection_type: open
  name: Forethought Triage API
  slug: open-forethought-triage-api
common:
- group: design
  href: https://artifacts.apis.io/forethought/rules/forethought-rules.yml
  title: ''
  type: Spectral
  url: rules/forethought-rules.yml
- group: design
  href: https://artifacts.apis.io/forethought/rules/forethought-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/forethought-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/forethought/vocabulary/forethought-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forethought-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/forethought/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forethought/data-model/forethought-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forethought-data-model.yml
- group: design
  href: https://artifacts.apis.io/forethought/errors/forethought-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forethought-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forethought/conformance/forethought-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forethought-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forethought/llms/forethought-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forethought-llms.txt
- group: agent
  href: https://artifacts.apis.io/forethought/well-known/forethought-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forethought-well-known.yml
- group: other
  href: https://artifacts.apis.io/forethought/hosts/forethought-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forethought-hosts.yml
- group: build
  href: https://artifacts.apis.io/forethought/integrations/forethought-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/forethought-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/forethought/vendors/forethought-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forethought-vendors.yml
- group: build
  href: https://artifacts.apis.io/forethought/packages/forethought-packages.yml
  title: ''
  type: Packages
  url: packages/forethought-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forethought.ai/terms-and-conditions-for-website-visitors
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forethought.ai/
- group: auth
  title: ''
  type: Security
  url: https://forethought.ai/platform/security
- group: company
  title: ''
  type: Newsroom
  url: https://forethought.ai/press
- group: other
  href: https://artifacts.apis.io/forethought/capabilities/forethought-capability-edges.yml
  title: Forethought Business Capability Map
  type: CapabilityMap
  url: capabilities/forethought-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/forethought/agentic-access/forethought-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forethought-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forethought/security/forethought-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forethought-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/forethought/security/forethought-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forethought-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forethought/authentication/forethought-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forethought-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://forethought.ai
- group: start
  title: ''
  type: Portal
  url: https://forethought.ai/platform
- group: docs
  title: ''
  type: Documentation
  url: https://support.forethought.ai/hc/en-us
- group: docs
  title: Solve API Developer Reference
  type: Documentation
  url: https://support.forethought.ai/hc/en-us/articles/31636750750227-Solve-API-Developer-Reference
- group: docs
  title: Triage API Guide
  type: Documentation
  url: https://support.forethought.ai/hc/en-us/articles/26701042038419-Triage-API-Guide-for-Users
- group: commercial
  title: ''
  type: Pricing
  url: https://forethought.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/forethought/plans/forethought-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forethought-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forethought/rate-limits/forethought-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forethought-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forethought/finops/forethought-finops.yml
  title: ''
  type: FinOps
  url: finops/forethought-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://forethought.ai/resource-center
- group: company
  title: Forethought AI Engineering Blog
  type: Blog
  url: https://engineering.forethought.ai/blog/
- group: company
  title: ''
  type: Careers
  url: https://forethought.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://forethought.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forethought-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/forethought_ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Forethought-Technologies
- group: build
  title: Solve iOS SDK
  type: SDKs
  url: https://github.com/Forethought-Technologies/solve-ios
- group: build
  title: Solve Android SDK
  type: SDKs
  url: https://github.com/Forethought-Technologies/solve-android
- group: build
  title: AutoChain (open-source LLM agent framework)
  type: Tools
  url: https://github.com/Forethought-Technologies/AutoChain
- group: docs
  title: AutoChain Docs
  type: Documentation
  url: https://autochain.forethought.ai
- group: other
  title: ''
  type: Channels
  url: ''
- group: other
  title: ''
  type: Customers
  url: ''
- group: other
  href: https://artifacts.apis.io/forethought/compliance/forethought-compliance.yml
  title: ''
  type: Attestations
  url: compliance/forethought-compliance.yml
created: '2026-05-24'
description: 'Forethought is a San Francisco-based generative AI customer-support platform. Its multi-agent product suite — Solve (omnichannel resolution), Triage (ticket classification and routing), Discover (knowledge-gap detection and article generation), Assist (agentic copilot for human agents), and Agent QA (automated quality scoring) — is powered by SupportGPT, Forethought''s fine-tuned generative AI engine. The platform supports chat, email, voice, Slack, mobile, and a Headless API channel, and integrates with Zendesk, Salesforce, Intercom, Front, Gorgias, Genesys, Five9, LiveChat, and knowledge sources including Notion, Document360, and Stonly. Forethought exposes two public REST APIs on the Enterprise plan: the Solve API (https://app.forethought.ai/solve/api/v1) for starting and continuing AI conversations and inspecting workspace context variables, and the Triage API (https://api.forethought.ai/api/predict) for classifying tickets against customer-trained models. Public iOS and
  Android SDKs (Forethought- Technologies/solve-ios, solve-android) embed Solve into mobile apps. The Forethought engineering team also maintains AutoChain, an open-source lightweight framework for building and testing LLM agents. Forethought is now part of Zendesk.'
examples:
- key_count: 2
  name: Solve Continue Conversation Example
  slug: solve-continue-conversation-example
- key_count: 2
  name: Solve Metadata Example
  slug: solve-metadata-example
- key_count: 2
  name: Solve Start Conversation Example
  slug: solve-start-conversation-example
- key_count: 2
  name: Triage Predict Example
  slug: triage-predict-example
features:
- Solve — omnichannel AI agent with end-to-end resolution across chat, email, voice, Slack, mobile, and headless API
- Triage — customer-trained ticket classification with ranked predictions and confidence scores
- Discover — automatic knowledge-gap detection and AI-drafted knowledge-base articles and Autoflows
- Assist — agentic AI copilot for human agents (ticket summaries, resolution guidance, AI-generated replies)
- Agent QA — automated quality reviews against customizable rubrics with performance dashboards
- SupportGPT — fine-tuned generative AI engine grounded in customer conversation history
- Autoflows — generative AI workflows that fully resolve customer issues end-to-end
- Context Variables — typed values (string, number, boolean, list, object) passed into Solve conversations
- Multilingual support across Solve and Triage
- Multi-brand support (2 brands Professional, 20 brands Enterprise)
- Browser Agent — operates inside the browser to interact with legacy applications without backend APIs
- Headless API channel for embedding into custom applications
- Outbound Call API for voice automation (provisioned by Customer Success)
- Public Solve iOS and Android SDKs (Apache-2.0)
- AutoChain — open-source lightweight framework for building and testing LLM agents (1.8k+ GitHub stars)
- Bearer-token authentication on both Solve API and Triage API
- Forethought API access available on the Enterprise plan
- Now part of Zendesk (acquired)
finops:
- has_sources: true
  method: generated
  name: Forethought Finops
  primary_unit: contract
  service_category: AI and Machine Learning
  slug: forethought-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forethought.png
integrations:
- category: Helpdesk
  name: Zendesk
- category: CRM
  name: Salesforce
- category: Helpdesk
  name: Intercom
- category: Contact Center
  name: Genesys
- category: Contact Center
  name: Five9
- category: Helpdesk
  name: Gorgias
- category: Chat
  name: LiveChat
- category: Helpdesk
  name: Front
- category: Knowledge
  name: Notion
- category: Knowledge
  name: Document360
- category: Knowledge
  name: Stonly
- category: API Connector
  name: Airtable
- category: API Connector
  name: Snowflake
- category: Contact Center
  name: 8x8
- category: Channel
  name: Slack
json_schemas:
- name: Forethought Solve Context Variable
  property_count: 4
  slug: forethought-context-variable
- name: Forethought Solve Conversation
  property_count: 12
  slug: forethought-conversation
- name: Forethought Triage Prediction
  property_count: 4
  slug: forethought-triage-prediction
json_structures:
- name: Forethought Conversation Structure
  property_count: 0
  slug: forethought-conversation-structure
- name: Forethought Triage Prediction Structure
  property_count: 0
  slug: forethought-triage-prediction-structure
jsonld:
- class_count: 0
  name: Forethought Context
  property_count: 3
  slug: forethought-context
layout: provider
modified: '2026-05-24'
name: Forethought
nav: Providers
network: true
overview: 'Forethought publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversations API, Metadata API, and Predictions API. Tagged areas include Artificial Intelligence, Customer Service, Generative AI, SupportGPT, and Conversational AI.


  The Forethought catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Forethought''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, tooling, and 37 more developer resources.'
plans:
- name: Forethought Plans Pricing
  plan_count: 6
  slug: forethought-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Forethought Rate Limits
  slug: forethought-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Forethought — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: forethought-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Forethought API Rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: forethought-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 17.9
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.41
  coverage:
    artifact_dirs: 35
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 45.5
    contract_quality: 72.0
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forethought/forethought-2026-06-20T181426.png
security:
- kind: authentication
  name: Forethought Authentication
  slug: forethought-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Forethought Domain Security
  slug: forethought-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Forethought Trust Center
  slug: forethought-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: conversation
  slug: forethought-conversation-skill
  url: https://artifacts.apis.io/forethought/skills/forethought-conversation-skill.md
- name: forethought-start-and-continue-conversation
  slug: forethought-start-and-continue-conversation
  url: https://artifacts.apis.io/forethought/skills/forethought-start-and-continue-conversation.md
slug: forethought
tags:
- Artificial Intelligence
- Customer Service
- Generative AI
- SupportGPT
- Conversational AI
- Ticket Triage
- AI Agents
- Voice AI
- Help Desk
- Multi-Agent
website: https://forethought.ai
---
