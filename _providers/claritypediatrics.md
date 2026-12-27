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
  href: https://artifacts.apis.io/claritypediatrics/security/claritypediatrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claritypediatrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.claritypediatrics.com
- group: start
  title: ''
  type: SignUp
  url: https://app.claritypediatrics.com
- group: operate
  title: ''
  type: Support
  url: https://claritypediatrics.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.claritypediatrics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.claritypediatrics.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/claritypediatrics/terms/claritypediatrics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claritypediatrics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claritypediatrics/privacy/claritypediatrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claritypediatrics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claritypediatrics/eligibility/claritypediatrics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claritypediatrics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/claritypediatrics/ai-preferences/claritypediatrics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/claritypediatrics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/claritypediatrics/data-license/claritypediatrics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claritypediatrics-data-license.yml
created: '2026-07-17'
description: Clarity Pediatrics is a virtual pediatric telehealth clinic that diagnoses and treats ADHD, anxiety, and childhood obesity in children ages 5-17, currently serving families in California and Texas. It combines clinical evaluations, medication management, and evidence-based behavioral programs — Behavioral Parent Training (BPT) and RUBI for ADHD, the SPACE program and a Teen Anxiety Program for anxiety, and lifestyle medicine for obesity — delivered by licensed multispecialty clinicians through video visits and weekly group sessions. It is a direct-to-consumer healthcare platform (parent app + provider referral) with no public developer or API surface at this time. Backed by Homebrew; added to the API Evangelist network from VC-portfolio discovery and enriched from its public web presence.
image: https://cdn.prod.website-files.com/64f8cec470905fd5deb8c6eb/6806ce0e01cc922c3032e782_e96fa4d9af642dcb252a1ff0201316e9_Main%20Preview.png
layout: provider
modified: '2026-07-18'
name: Claritypediatrics
nav: Providers
network: true
overview: 'Claritypediatrics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Pediatrics, and Mental Health.


  Claritypediatrics'' developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/claritypediatrics/claritypediatrics-2026-07-25T205509.png
security:
- kind: domain-security
  name: Claritypediatrics Domain Security
  slug: claritypediatrics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: claritypediatrics
tags:
- Company
- Healthcare
- Telehealth
- Pediatrics
- Mental Health
- ADHD
- Digital Health
website: https://www.claritypediatrics.com
---
