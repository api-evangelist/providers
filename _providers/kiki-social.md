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
  href: https://artifacts.apis.io/kiki-social/hosts/kiki-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kiki-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiki-social/vendors/kiki-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kiki-social-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kiki-social/security/kiki-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiki-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kiki.social
- group: docs
  title: ''
  type: Documentation
  url: https://kikihub.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kikihub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kikihub.com/policy
- group: operate
  title: ''
  type: Support
  url: https://kikihub.com/support
- group: commercial
  href: https://artifacts.apis.io/kiki-social/terms/kiki-social-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kiki-social-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kiki-social/privacy/kiki-social-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kiki-social-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kiki-social/eligibility/kiki-social-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kiki-social-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kiki-social/ai-preferences/kiki-social-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kiki-social-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kiki-social/data-license/kiki-social-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kiki-social-data-license.yml
created: '2026-10-21'
description: Kiki operates the Kikihub platform, a social networking app that helps users discover and connect with nearby people for chatting, dating, and community events. The service offers location‑based matching, real‑time messaging, and event organization features across iOS and Android. It emphasizes privacy, user‑generated content, and a vibrant community experience, positioning itself as a modern alternative to traditional social apps.
image: https://kikihub.com/img/social/og-image.jpg?v=2
layout: provider
modified: '2026-10-21'
name: Kiki
nav: Providers
network: true
overview: 'Kiki is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Mobile, Networking, and Community.


  Kiki''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiki-social/kiki-social-2026-11-03T134412.png
security:
- kind: domain-security
  name: Kiki Domain Security
  slug: kiki-social-domain-security
  summary_line: TLSv1.3
slug: kiki-social
tags:
- Company
- Social
- Mobile
- Networking
- Community
website: https://kiki.social
---
