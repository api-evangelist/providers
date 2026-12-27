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
- group: auth
  href: https://artifacts.apis.io/soldaai/security/soldaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldaai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solda.ai
- group: company
  title: ''
  type: Blog
  url: https://solda.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solda.ai/regulations/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solda.ai/regulations/privacy
- group: commercial
  href: https://artifacts.apis.io/soldaai/terms/soldaai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soldaai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soldaai/privacy/soldaai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soldaai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soldaai/eligibility/soldaai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soldaai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/soldaai/data-license/soldaai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soldaai-data-license.yml
created: '2026-07-17'
description: Solda.ai is an AI sales-agent platform that provides fully automated, autonomous sales departments powered by AI agents. Its voice- and text-based AI sales representatives execute the full sales cycle end to end, handling outbound cold outreach, inbound calls, follow-ups, callbacks, conversion optimization via A/B testing, and use cases such as credit-card and loan upselling, card activation, debt collection, and B2B lead qualification. The company markets primarily to banking and fintech customers and states compliance with SOC 2, HIPAA, and the EU AI Act. Solda.ai is a venture-backed company (Accel portfolio) headquartered in Middletown, Delaware. As of this enrichment pass the company exposes a marketing site, blog, and legal pages, but publishes no public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soldaai.png
layout: provider
modified: '2026-07-21'
name: Solda.ai
nav: Providers
network: true
overview: 'Solda.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Voice AI, and AI Agents.


  Solda.ai''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soldaai/soldaai-2026-10-11T130055.png
security:
- kind: domain-security
  name: Solda.ai Domain Security
  slug: soldaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soldaai
tags:
- Company
- Artificial Intelligence
- Sales
- Voice AI
- AI Agents
- Sales Automation
- Fintech
website: https://solda.ai
---
