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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/nix/security/nix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nixbiosensors.com/
- group: company
  title: ''
  type: Blog
  url: https://nixbiosensors.com/pages/hydration-blog
- group: operate
  title: ''
  type: Support
  url: https://nixbiosensors.com/pages/troubleshooting-support-hub
- group: operate
  title: ''
  type: HelpCenter
  url: https://nixbiosensors.com/pages/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://nixbiosensors.com/collections/all-products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nixbiosensors.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nixbiosensors.com/pages/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/nix/terms/nix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nix/privacy/nix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nix/eligibility/nix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nix/ai-preferences/nix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nix/data-license/nix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nix-data-license.yml
created: '2026-07-17'
description: 'Nix (Nix Biosensors) develops wearable biosensor technology that analyzes sweat to deliver real-time hydration and electrolyte data. Its lightweight single-use biosensor patch continuously measures fluid and electrolyte losses and provides personalized hydration guidance to athletes, service members, and laborers. The company ships two consumer/enterprise offerings: Nix Solo, an individual app for self-monitoring hydration, and Nix Pro, a group-monitoring platform that lets coaches and supervisors track multiple users. Nix is a Techstars portfolio company. As of this enrichment pass it operates a direct-to-consumer commerce and mobile-app business with no public developer program, API documentation, or SDK surface.'
image: https://nixbiosensors.com/
layout: provider
modified: '2026-07-20'
name: Nix
nav: Providers
network: true
overview: 'Nix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biosensors, Wearables, Hydration, and Health.


  Nix''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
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
screenshot: https://apis.io/screenshots/nix/nix-2026-08-07T185350.png
security:
- kind: domain-security
  name: Nix Domain Security
  slug: nix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nix
tags:
- Company
- Biosensors
- Wearables
- Hydration
- Health
- Sports
- IoT
website: https://nixbiosensors.com/
---
