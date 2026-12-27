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
  url: https://www.sunday.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.sunday.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.sunday.ai/beta-program
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunday.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sunday.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sunday-robotics/security/sunday-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunday-robotics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sunday-robotics/terms/sunday-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunday-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunday-robotics/privacy/sunday-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunday-robotics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sunday-robotics/data-license/sunday-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sunday-robotics-data-license.yml
created: '2026-07-17'
description: Sunday Robotics is a consumer robotics company building Memo, an autonomous home robot that handles household chores such as clearing dishes, loading the dishwasher, pulling espresso shots, and folding laundry. The robot is trained on human demonstrations captured with the company's proprietary Skill Capture Glove and runs on the ACT family of robot foundation models. Founded as a physical-AI company and backed by Bain Capital Ventures, Sunday is pre-launch with a beta program opening in late 2026. As of this profile the company publishes no public API, developer portal, SDK, or technical documentation; this record captures its public web and security surface only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunday-robotics.png
layout: provider
modified: '2026-07-21'
name: Sunday Robotics
nav: Providers
network: true
overview: 'Sunday Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Robotics, Home Automation, and Consumer Hardware.


  Sunday Robotics'' developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunday-robotics/sunday-robotics-2026-09-02T161208.png
security:
- kind: domain-security
  name: Sunday Robotics Domain Security
  slug: sunday-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sunday-robotics
tags:
- Company
- Physical AI
- Robotics
- Home Automation
- Consumer Hardware
- Artificial Intelligence
- Foundation Models
website: https://www.sunday.ai/
---
