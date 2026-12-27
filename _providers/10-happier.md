---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.tenpercent.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.meditatehappier.com/ — a different registrable domain (tenpercent.com -> meditatehappier.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/10-happier/security/10-happier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/10-happier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tenpercent.com
- group: company
  title: ''
  type: Blog
  url: https://www.tenpercent.com/meditationblog
- group: operate
  title: ''
  type: Support
  url: https://support.meditatehappier.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.tenpercent.com/start/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tenpercent.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tenpercent.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/10-happier/terms/10-happier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/10-happier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/10-happier/privacy/10-happier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/10-happier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/10-happier/eligibility/10-happier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/10-happier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/10-happier/ai-preferences/10-happier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/10-happier-ai-preferences.yml
created: '2026-07-17'
description: 10% Happier (now branded Happier Meditation) is a consumer meditation and mindfulness app founded on the best-selling book "10% Happier" by ABC News anchor Dan Harris. The service delivers personalized, science-backed guided meditations, courses, and sleep content from well-known teachers through native iOS and Android apps and a web player, aimed at helping skeptics and busy people build a sustainable mindfulness practice for stress, sleep, focus, and relationships. It operates on a subscription model. This profile was surfaced as a portfolio company of Trinity Ventures and enriched by the API Evangelist pipeline; 10% Happier is a direct-to-consumer app and does not publish a public developer API, so this record captures its identity, web properties, and domain-security posture.
image: https://cdn.prod.website-files.com/6611724b5b44cc23c5935b60/66df9f1dd7463ab1a43043bc_happier_logolockup_charcoal.png
layout: provider
modified: '2026-07-17'
name: 10% Happier
nav: Providers
network: true
overview: '10% Happier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Meditation, Mindfulness, and Wellness.


  10% Happier''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/10-happier/10-happier-2026-07-25T181032.png
security:
- kind: domain-security
  name: 10% Happier Domain Security
  slug: 10-happier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 10-happier
tags:
- Company
- Consumer
- Meditation
- Mindfulness
- Wellness
- Mobile App
- Health
website: https://www.tenpercent.com
---
