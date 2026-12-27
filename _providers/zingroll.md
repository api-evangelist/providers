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
  href: https://artifacts.apis.io/zingroll/security/zingroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zingroll-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zingroll.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zingroll.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zingroll.com/terms
- group: operate
  title: ''
  type: HelpCenter
  url: https://zingroll.com/faq
- group: commercial
  href: https://artifacts.apis.io/zingroll/terms/zingroll-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zingroll-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zingroll/privacy/zingroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zingroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zingroll/eligibility/zingroll-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zingroll-eligibility.yml
created: '2026-07-17'
description: Zingroll is a consumer AI entertainment platform that generates personalized episodic video shows starring the user. A person uploads a single selfie and Zingroll casts them as the lead in an AI-generated series spanning up to 200 episodes across genres including action, romance, horror, and comedy, which can then be watched and shared. Backed by Accel, Zingroll operates in the AI media and generative-video space. The company runs a public consumer web application at zingroll.com but publishes no public developer API, SDK, or documentation surface at this time; this profile tracks it in the API Evangelist network as an AI-sector lead.
image: https://zingroll.com/zlogo.png
layout: provider
modified: '2026-07-21'
name: Zingroll
nav: Providers
network: true
overview: Zingroll is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Entertainment.
random_paper: 1
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zingroll/zingroll-2026-09-02T171751.png
security:
- kind: domain-security
  name: Zingroll Domain Security
  slug: zingroll-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zingroll
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Entertainment
- Media
- Consumer
website: https://www.zingroll.com
---
