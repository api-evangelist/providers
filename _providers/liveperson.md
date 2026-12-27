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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Comprehensive set of REST APIs for managing conversations across messaging channels, including agent operations, consumer messaging, conversation history, and engagement events.
  name: LivePerson Conversational Cloud API
  slug: conversational-cloud-api
- description: Programmatic access to natural language understanding, intent recognition, and conversation classification capabilities of the LivePerson platform.
  name: LivePerson Intent Manager API
  slug: intent-manager-api
- description: APIs for designing, deploying, and managing chatbots and dialog flows built with LivePerson Conversation Builder.
  name: LivePerson Conversation Builder API
  slug: conversation-builder-api
- description: APIs for managing knowledge bases, articles, and AI-driven knowledge retrieval used by bots and agents in LivePerson conversations.
  name: LivePerson KnowledgeAI API
  slug: knowledgeai-api
- description: Real-time and historical operational metrics for messaging conversations, including queues, agent activity, and SLA performance.
  name: LivePerson Messaging Operations API
  slug: messaging-operations-api
- description: Bulk historical conversation analytics and data export API for offline analysis of LivePerson messaging activity.
  name: LivePerson Data Access API
  slug: data-access-api
- description: API for retrieving historical chat and messaging engagement records, including transcripts, attributes, and survey results.
  name: LivePerson Engagement History API
  slug: engagement-history-api
- description: Authentication API for obtaining bearer tokens for application and user access to the LivePerson Conversational Cloud APIs.
  name: LivePerson Login Service API
  slug: login-service-api
- description: Serverless platform for building, deploying, and invoking custom functions that extend LivePerson conversational workflows.
  name: LivePerson Functions
  slug: functions
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/liveperson/plans/liveperson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveperson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liveperson/rate-limits/liveperson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liveperson-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liveperson/finops/liveperson-finops.yml
  title: ''
  type: FinOps
  url: finops/liveperson-finops.yml
- group: auth
  href: https://artifacts.apis.io/liveperson/security/liveperson-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveperson-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/liveperson/security/liveperson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveperson-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liveperson
- group: company
  title: ''
  type: Website
  url: https://www.liveperson.com
- group: start
  title: ''
  type: Portal
  url: https://developers.liveperson.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.liveperson.com/getting-started.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.liveperson.com/getting-started-with-liveperson-apis.html
- group: auth
  title: ''
  type: Authentication
  url: https://developers.liveperson.com/login-service-api-overview.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liveperson.com/
- group: company
  title: ''
  type: Blog
  url: https://www.liveperson.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LivePersonInc
- group: build
  title: ''
  type: Integrations
  url: https://www.liveperson.com/partners/
- group: other
  href: https://artifacts.apis.io/liveperson/compliance/liveperson-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liveperson-compliance.yml
created: '2025-01-14'
description: LivePerson is a leading provider of conversational AI and digital customer engagement technology. Their platform enables enterprises to design, deploy, and manage AI-powered messaging, voice, and agent-assisted conversations across web, mobile, and social channels, with a comprehensive suite of REST APIs covering conversation orchestration, contact center management, reporting, messaging, and security.
finops:
- has_sources: false
  method: generated
  name: LivePerson Finops
  primary_unit: request
  service_category: API
  slug: liveperson-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liveperson.png
layout: provider
modified: '2026-04-28'
name: LivePerson
nav: Providers
network: true
overview: 'LivePerson is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Conversational AI, Customer Engagement, Messaging, Contact Center, and Bots.


  LivePerson''s developer surface includes developer portal, documentation, getting-started guide, authentication, engineering blog, and 11 more developer resources.'
plans:
- name: LivePerson Plans Pricing
  plan_count: 3
  slug: liveperson-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: LivePerson Rate Limits
  slug: liveperson-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveperson/liveperson-2026-06-20T184616.png
security:
- kind: domain-security
  name: LivePerson Domain Security
  slug: liveperson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LivePerson Trust Center
  slug: liveperson-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: liveperson
tags:
- Conversational AI
- Customer Engagement
- Messaging
- Contact Center
- Bots
- Chat
website: https://www.liveperson.com
---
