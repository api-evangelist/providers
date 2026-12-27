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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://eleos.health
- group: docs
  title: ''
  type: Documentation
  url: https://eleos.health/documentation/
- group: company
  title: ''
  type: Blog
  url: https://eleos.health/resources/?_category=blog-posts
- group: operate
  title: ''
  type: Support
  url: https://eleos.health/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eleos.health/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eleos.health/terms/
- group: auth
  href: https://artifacts.apis.io/eleos-health/security/eleos-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eleos-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eleos.health/
- group: auth
  href: https://artifacts.apis.io/eleos-health/security/eleos-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eleos-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eleos-health/llms/eleos-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eleos-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eleos-health/terms/eleos-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eleos-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eleos-health/privacy/eleos-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eleos-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eleos-health/eligibility/eleos-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eleos-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eleos-health/ai-preferences/eleos-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eleos-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eleos-health/data-license/eleos-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eleos-health-data-license.yml
created: '2026-07-17'
description: Eleos Health is the most widely adopted AI platform in behavioral and community-based healthcare. Founded in 2020 and headquartered in Waltham, Massachusetts, Eleos delivers purpose-built AI workflow agents that span clinical documentation, compliance, and revenue cycle management. The platform embeds directly inside providers' existing web-based electronic health records (EHRs) via a lightweight browser extension for both in-person and telehealth sessions, turning ambient session capture or quick text summaries into structured, payer-ready progress notes and cutting documentation time by roughly 70%. Eleos Compliance reviews every note against common risk areas (note cloning, empty notes, interventions, progress mentions, action plans, and the golden thread), and its revenue cycle tooling automates eligibility checks and claim protection. Deployed across 120+ care organizations in 30+ states, Eleos integrates without custom API builds; it is backed by Menlo Ventures and Greenfield
  Partners.
image: https://eleos.health/wp-content/themes/eleos/twg/assets/images/favicon.png
layout: provider
modified: '2026-07-19'
name: Eleos Health
nav: Providers
network: true
overview: 'Eleos Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Behavioral Health, Healthcare AI, Clinical Documentation, and Compliance.


  Eleos Health''s developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eleos-health/eleos-health-2026-07-25T213132.png
security:
- kind: domain-security
  name: Eleos Health Domain Security
  slug: eleos-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Eleos Health Trust Center
  slug: eleos-health-trust-center
  summary_line: SOC 2, ISO/IEC 27001, ISO/IEC 42001:2023, HIPAA, NIST CSF
slug: eleos-health
tags:
- Company
- Behavioral Health
- Healthcare AI
- Clinical Documentation
- Compliance
- Revenue Cycle Management
- Electronic Health Records
- Community-Based Care
- Mental Health
website: https://eleos.health
---
