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
- group: other
  href: https://artifacts.apis.io/humantalk/hosts/humantalk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humantalk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/humantalk/security/humantalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humantalk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humantalk.io/
- group: operate
  title: ''
  type: Support
  url: https://humantalk.io/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humantalk.io/terms/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humantalk.io/terms/privacy.php
- group: docs
  title: ''
  type: Documentation
  url: https://humantalk.io/tutorials/
- group: commercial
  href: https://artifacts.apis.io/humantalk/terms/humantalk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humantalk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humantalk/privacy/humantalk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humantalk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/humantalk/eligibility/humantalk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humantalk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/humantalk/data-license/humantalk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humantalk-data-license.yml
created: '2026-10-20'
description: HumanPal.io (operating as HumanTalk) offers an AI-powered content creation platform that provides unlimited text generation, multilingual text‑to‑speech with over 800 realistic voice clones, and tools for rewriting, summarizing, and translating content. The service is marketed as a one‑time purchase with no recurring fees, targeting creators, marketers, and businesses seeking high‑quality, emotionally expressive AI voices and automated script writing. Features include AI‑generated scripts, voice demos, and a suite of tools for SEO‑optimized content, all delivered via a web interface.
image: https://humantalk.io/yes/assets/images/client.png
layout: provider
modified: '2026-10-20'
name: HumanPal.io
nav: Providers
network: true
overview: 'HumanPal.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content Generation, Text-to-Speech, Marketing, and Software-as-a-Service.


  HumanPal.io''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humantalk/humantalk-2026-11-03T133540.png
security:
- kind: domain-security
  name: HumanPal.io Domain Security
  slug: humantalk-domain-security
  summary_line: TLSv1.3
slug: humantalk
tags:
- Artificial Intelligence
- Content Generation
- Text-to-Speech
- Marketing
- Software-as-a-Service
website: https://humantalk.io/
---
