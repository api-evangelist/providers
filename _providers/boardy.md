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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.boardy.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boardy.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boardy.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://substack.com/@boardyboardman
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boardy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/boardyai
- group: agent
  href: https://artifacts.apis.io/boardy/llms/boardy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boardy-llms.txt
- group: auth
  href: https://artifacts.apis.io/boardy/security/boardy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boardy/terms/boardy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boardy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boardy/privacy/boardy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boardy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boardy/eligibility/boardy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boardy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boardy/ai-preferences/boardy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boardy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boardy/data-license/boardy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boardy-data-license.yml
created: '2026-07-17'
description: Boardy is an AI networking agent — an "AI Superconnector" that facilitates meaningful professional introductions. Users message Boardy (via chat and voice) to describe who they want to meet, and it matches them with relevant people from its network, sharing contact details only after both parties explicitly opt in to connect. Boardy is a free consumer product backed by Creandum; it uses public LinkedIn profile information to facilitate introductions and documents its data handling in a GDPR-aligned privacy policy and terms of service. Boardy publishes no public developer API, SDKs, or OpenAPI at this time — its public surface is a marketing site, legal pages, and an llms.txt for AI agents.
image: https://www.boardy.ai/opengraph-image?1d13c07a90c6fbae
layout: provider
modified: '2026-07-18'
name: Boardy
nav: Providers
network: true
overview: 'Boardy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Networking, Professional Networking, and Introductions.


  Boardy''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boardy/boardy-2026-07-25T203521.png
security:
- kind: domain-security
  name: Boardy Domain Security
  slug: boardy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boardy
tags:
- Company
- Artificial Intelligence
- Networking
- Professional Networking
- Introductions
- AI Agents
- Voice Agents
- Superconnector
website: https://www.boardy.ai/
---
