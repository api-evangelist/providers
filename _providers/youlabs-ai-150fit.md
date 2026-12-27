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
api_count: 1
apis:
- description: GraphQL API providing health intelligence data.
  name: YouLabs AI GraphQL API
  slug: youlabs-ai-graphql-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/youlabs-ai-150fit/hosts/youlabs-ai-150fit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youlabs-ai-150fit-hosts.yml
- group: other
  href: https://artifacts.apis.io/youlabs-ai-150fit/vendors/youlabs-ai-150fit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youlabs-ai-150fit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://150.fit/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://150.fit/privacy.html
- group: auth
  href: https://artifacts.apis.io/youlabs-ai-150fit/security/youlabs-ai-150fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youlabs-ai-150fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://150.fit/
- group: docs
  title: ''
  type: Documentation
  url: https://150.fit/science.html
- group: start
  title: ''
  type: GettingStarted
  url: https://150.fit/programme.html
- group: company
  title: ''
  type: Blog
  url: https://150.fit/blog
- group: operate
  title: ''
  type: Contact
  url: mailto:health@youlabs.co
- group: commercial
  href: https://artifacts.apis.io/youlabs-ai-150fit/terms/youlabs-ai-150fit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/youlabs-ai-150fit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/youlabs-ai-150fit/privacy/youlabs-ai-150fit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youlabs-ai-150fit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/youlabs-ai-150fit/eligibility/youlabs-ai-150fit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/youlabs-ai-150fit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/youlabs-ai-150fit/ai-preferences/youlabs-ai-150fit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/youlabs-ai-150fit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/youlabs-ai-150fit/data-license/youlabs-ai-150fit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/youlabs-ai-150fit-data-license.yml
created: '2026-10-29'
description: YouLabs AI (150.fit) offers an AI-driven health intelligence platform that provides personalized, data‑driven health insights. By integrating whole‑genome sequencing, over 400 biomarkers, DNA methylation analysis, and fitness metrics, the service creates a longitudinal health profile. Users receive a detailed health report, a biological age estimate, and a customized protocol managed by AI and medical professionals to optimize health outcomes. The platform emphasizes longevity, metabolic health, and continuous monitoring through regular biomarker assessments and AI‑guided adjustments.
image: https://150.fit/assets/img/og-image.png
layout: provider
modified: '2026-10-29'
name: YouLabs AI (150.fit)
nav: Providers
network: true
overview: 'YouLabs AI (150.fit) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Artificial Intelligence, Longevity, and Personalization.


  YouLabs AI (150.fit)''s developer surface includes documentation, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 17.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/youlabs-ai-150fit/youlabs-ai-150fit-2026-11-03T150545.png
security:
- kind: domain-security
  name: YouLabs AI (150.fit) Domain Security
  slug: youlabs-ai-150fit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: youlabs-ai-150fit
tags:
- Company
- Health
- Artificial Intelligence
- Longevity
- Personalization
website: https://150.fit/
---
