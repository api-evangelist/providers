---
access_model:
  confidence: medium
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 13
asyncapis:
- description: ''
  name: Yellowai Event Webhooks
  slug: yellowai-event-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/yellowai/security/yellowai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yellowai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://yellow.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://yellow.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://yellow.ai/
- group: commercial
  href: https://artifacts.apis.io/yellowai/terms/yellowai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yellowai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yellowai/privacy/yellowai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yellowai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yellowai/eligibility/yellowai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yellowai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yellowai/ai-preferences/yellowai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yellowai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yellowai/data-license/yellowai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yellowai-data-license.yml
created: '2026-07-17'
description: 'Yellow.ai is a company surfaced as a portfolio company of sapphire-ventures and added to the API Evangelist network as a stub for enrichment. Sector: ai. This profile is a lead awaiting the enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yellowai.png
json_schemas:
- name: GetApiAgentsPublicV1TicketsResponse
  property_count: 5
  slug: yellowai-get-api-agents-public-v1-tickets-response
- name: GetApiAgentsSettingsCustomAppConfigResponse
  property_count: 9
  slug: yellowai-get-api-agents-settings-custom-app-config-response
- name: PostApiAgentsSettingsCustomAppConfigRequest
  property_count: 9
  slug: yellowai-post-api-agents-settings-custom-app-config-request
- name: PostApiEngagementsNotificationsV2PushRequest
  property_count: 2
  slug: yellowai-post-api-engagements-notifications-v2-push-request
- name: PostRequest
  property_count: 5
  slug: yellowai-post-request
- name: PutTicketsIdRequest
  property_count: 8
  slug: yellowai-put-tickets-id-request
jsonld:
- class_count: 10
  name: Yellowai Context
  property_count: 34
  slug: yellowai-context
layout: provider
modified: '2026-10-06'
name: Yellow.ai
nav: Providers
network: true
overview: 'Yellow.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, Chatbots, and Voice AI.


  The Yellow.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Yellow.ai''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Yellow.ai Plans Pricing
  plan_count: 2
  slug: yellowai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Yellow.ai API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: yellowai-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 17.9
      score: 7.4
      weight: 0.15
    base: 28.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
  coverage:
    artifact_dirs: 29
    catalog_earned: 50.5
    catalog_earned_first_party: 8.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 26.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yellowai/yellowai-2026-09-02T171238.png
security:
- kind: authentication
  name: Yellow.ai Authentication
  slug: yellowai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Yellow.ai Domain Security
  slug: yellowai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yellow.ai Trust Center
  slug: yellowai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: yellowai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Chatbots
- Voice AI
- Customer Service
- AI Agents
website: https://yellow.ai/
---
