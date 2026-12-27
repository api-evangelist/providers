---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://calldesk.ai
- group: company
  title: ''
  type: Blog
  url: https://calldesk.ai/blog
- group: build
  title: ''
  type: Integrations
  url: https://calldesk.ai/integrations
- group: operate
  title: ''
  type: Support
  url: https://calldesk.ai/contact
- group: start
  title: ''
  type: Login
  url: https://studio.calldesk.fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calldesk.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calldesk.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://calldesk.ai/security
- group: auth
  href: https://artifacts.apis.io/calldesk/security/calldesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calldesk-domain-security.yml
- group: design
  href: https://artifacts.apis.io/calldesk/conformance/calldesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calldesk-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/calldesk/terms/calldesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calldesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calldesk/privacy/calldesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calldesk-privacy-policy.yml
created: '2026-07-17'
description: Calldesk (calldesk.ai) is a French-founded, EU-focused provider of AI voice agents that automate inbound and outbound customer-service phone calls for enterprise contact centers. Its cloud platform designs, deploys, and monitors custom LLM-driven callbots that qualify, identify, and route callers, answer FAQs, create tickets, and transfer to human agents with summaries, speaking 80+ languages and integrating with existing SIP/telephony stacks and CRM/help-desk tools such as Salesforce and Zendesk. Calldesk processes tens of millions of calls per year for enterprises across insurance, energy, banking, retail, logistics, travel, and auto-leasing, marketing outcomes such as up to 80% call automation and up to 50% cost reduction. Integrations are delivered via a REST API and data export (sFTP data lake); there is no public developer portal or OpenAPI. Added to the API Evangelist network as a point-nine portfolio company.
image: https://framerusercontent.com/images/E8tAQ42y4oi2bGZBWfb5eoLzbs.png
layout: provider
modified: '2026-07-18'
name: CallDesk
nav: Providers
network: true
overview: 'CallDesk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Conversational AI, Contact Center, and Customer Service.


  CallDesk''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 17.9
      score: 18.9
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calldesk/calldesk-2026-07-25T204237.png
security:
- kind: domain-security
  name: CallDesk Domain Security
  slug: calldesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calldesk
tags:
- Company
- Voice AI
- Conversational AI
- Contact Center
- Customer Service
- Call Center Automation
- Voice Agents
- Enterprise
website: https://calldesk.ai
---
