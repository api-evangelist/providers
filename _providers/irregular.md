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
- group: auth
  href: https://artifacts.apis.io/irregular/security/irregular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irregular-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.irregular.com/
- group: company
  title: ''
  type: Blog
  url: https://www.irregular.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.irregular.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/irregular/privacy/irregular-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/irregular-privacy-policy.yml
created: '2026-07-17'
description: Irregular (formerly Pattern Labs) is a frontier AI security lab founded in 2023 by Dan Lahav and Eli David with the mission of protecting the world as AI systems become increasingly capable and sophisticated. The company runs security assessments and red-team evaluations against advanced frontier AI models, works to set security standards for the frontier AI industry, and is trusted by major AI labs to evaluate model risk. Irregular raised $80M co-led by Sequoia Capital and Redpoint Ventures at a $450M valuation. This API Evangelist profile was surfaced as a Redpoint Ventures portfolio company; Irregular publishes no public API, SDK, or developer portal at this time, so this record captures company identity and domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/irregular.png
layout: provider
modified: '2026-07-19'
name: Irregular
nav: Providers
network: true
overview: 'Irregular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, AI Security, Frontier AI, and AI Safety.


  Irregular''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 17.9
      score: 7.0
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irregular/irregular-2026-07-25T222925.png
security:
- kind: domain-security
  name: Irregular Domain Security
  slug: irregular-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: irregular
tags:
- Company
- Cybersecurity
- AI Security
- Frontier AI
- AI Safety
- Security Research
- Model Risk Evaluation
website: https://www.irregular.com/
---
