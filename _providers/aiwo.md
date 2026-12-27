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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aiwo/llms/aiwo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiwo-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiwo/well-known/aiwo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiwo-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiwo/vendors/aiwo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiwo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiwo/security/aiwo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiwo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiwo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiwo.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiwo.com/pages/aiwo-terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://aiwo.com/blogs/blog
- group: commercial
  href: https://artifacts.apis.io/aiwo/terms/aiwo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiwo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiwo/privacy/aiwo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiwo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiwo/eligibility/aiwo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiwo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiwo/ai-preferences/aiwo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiwo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aiwo/data-license/aiwo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiwo-data-license.yml
created: '2026-09-22'
description: Aiwo Limited is a science‑driven longevity hub offering advanced health screenings, personalized treatment plans, tailored supplements, and wellness therapies. Their platform combines cutting‑edge diagnostics with AI‑powered insights to help adults improve health, energy, and lifespan.
layout: provider
modified: '2026-09-22'
name: Aiwo
nav: Providers
network: true
overview: 'Aiwo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Longevity, Wellness, Diagnostics, and Artificial Intelligence.


  Aiwo''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiwo/aiwo-2026-10-11T093511.png
security:
- kind: domain-security
  name: Aiwo Domain Security
  slug: aiwo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiwo
tags:
- Health
- Longevity
- Wellness
- Diagnostics
- Artificial Intelligence
website: https://aiwo.com/
---
