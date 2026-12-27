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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authentication-gated runtime API for the Hunters SOC platform, used for data ingestion (API/webhook collection) and platform automation. No public OpenAPI is published; the developer knowledge base is
  name: Hunters SOC Platform API
  slug: hunters-soc-platform-api
artifact_total: 3
asyncapis:
- description: ''
  name: Hunters Webhooks
  slug: hunters-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.hunters.security/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hunters.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.hunters.security/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.hunters.ai/
- group: start
  title: ''
  type: Login
  url: https://app.hunters.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hunters.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hunters.security/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hunters.ai/
- group: operate
  href: https://artifacts.apis.io/hunters/changelog/hunters-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hunters-changelog.yml
- group: design
  href: https://artifacts.apis.io/hunters/asyncapi/hunters-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hunters-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hunters/llms/hunters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunters-llms.txt
- group: auth
  href: https://artifacts.apis.io/hunters/security/hunters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunters-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hunters/terms/hunters-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hunters-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hunters/privacy/hunters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hunters-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hunters/eligibility/hunters-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hunters-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hunters/ai-preferences/hunters-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hunters-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hunters/data-license/hunters-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hunters-data-license.yml
created: '2026-07-17'
description: Hunters is an AI-driven, next-generation SIEM and SOC platform that helps security operations teams do more with less by automating threat detection, triage, investigation, correlation, and response across an organization's entire security stack. It ingests data from cloud, identity, endpoint, and network sources (including customer-owned Snowflake and cloud data lakes), applies built-in detectors and threat-hunting content, and surfaces the alerts that matter with automated enrichment. Hunters exposes an API/webhook data ingestion path and outbound webhook automation recipes; the runtime API at api.hunters.ai is authentication-gated and no public OpenAPI is published. This profile was surfaced as a portfolio company of Bessemer Venture Partners and enriched by the API Evangelist enrichment pipeline.
image: https://www.hunters.security/favicon.ico
layout: provider
modified: '2026-07-19'
name: Hunters
nav: Providers
network: true
overview: 'Hunters is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, SIEM, SOC, and Threat Detection.


  The Hunters catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Hunters'' developer surface includes documentation, engineering blog, signup flow, changelog, and 13 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 29.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hunters/hunters-2026-07-25T221736.png
security:
- kind: domain-security
  name: Hunters Domain Security
  slug: hunters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hunters
tags:
- Company
- Cybersecurity
- SIEM
- SOC
- Threat Detection
- Security Operations
- Incident Response
- Threat Hunting
website: https://www.hunters.security/
---
