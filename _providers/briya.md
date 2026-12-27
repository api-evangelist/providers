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
- group: company
  title: ''
  type: Blog
  url: https://briya.com/briya-in-the-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://briya.com/feed/
- group: auth
  href: https://artifacts.apis.io/briya/security/briya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://briya.com/
- group: start
  title: ''
  type: SignUp
  url: https://briya.com/briya-aire-signup/
- group: start
  title: ''
  type: Login
  url: http://aire.briya.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://briya.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://briya.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/briya/terms/briya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/briya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/briya/privacy/briya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/briya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/briya/eligibility/briya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/briya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/briya/ai-preferences/briya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/briya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/briya/data-license/briya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/briya-data-license.yml
created: '2026-07-17'
description: Briya builds AIRE (AI Research Environment), a privacy-first AI platform for healthcare and clinical research that lets researchers analyze real-world medical data without writing code. AIRE trains AI models on real-world data and provides domain-specific agents for literature review, hypothesis testing, population and cohort analysis, study design, and manuscript-ready output with built-in validation. Data is accessed across multiple sources without centralizing it into a warehouse, with a compliance posture aimed at HIPAA, GDPR, and FDA/EMA regulatory standards. Briya serves emerging biotech, life sciences organizations, academic institutions, and healthcare systems, with offices in New York, Nashville, and Tel Aviv. The company is backed by Insight Partners. This API Evangelist profile is an enrichment pass on a portfolio lead; Briya publishes no public developer API surface at this time.
image: https://briya.com/wp-content/uploads/2025/07/Asset-2.svg
layout: provider
modified: '2026-10-06'
name: Briya
nav: Providers
network: true
overview: 'Briya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Research, and Life Sciences.


  Briya''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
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
screenshot: https://apis.io/screenshots/briya/briya-2026-07-25T203931.png
security:
- kind: domain-security
  name: Briya Domain Security
  slug: briya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: briya
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Research
- Life Sciences
- Data Analytics
- Biotechnology
- HIPAA
website: https://briya.com/
---
