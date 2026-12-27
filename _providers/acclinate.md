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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.acclinate.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://acclinate.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.acclinate.com/
- group: operate
  title: ''
  type: Support
  url: https://acclinate.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acclinate.com/terms-of-use-acclinate
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acclinate.com/privacy
- group: auth
  href: https://artifacts.apis.io/acclinate/security/acclinate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acclinate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/acclinate/terms/acclinate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acclinate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acclinate/privacy/acclinate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acclinate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acclinate/eligibility/acclinate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acclinate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acclinate/ai-preferences/acclinate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acclinate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acclinate/data-license/acclinate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acclinate-data-license.yml
created: '2026-07-17'
description: Acclinate is a health-equity technology company that improves clinical trial diversity by building trust with historically underrepresented communities. Its NOWINCLUDED community platform engages 250,000+ members with culturally relevant content and in-person events, while its proprietary e-DICT AI/ML engine transforms community trust signals into predictive enrollment intelligence — participation-probability scoring, demographic forecasting, and real-time dashboards for pharmaceutical sponsors and CROs. Acclinate operates as a managed service across a three-stage trust model (Access, Engage, Mobilize) rather than a self-service developer platform; no public API, developer portal, or API documentation is published as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acclinate.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.acclinate.com over HTTP.
  name: Acclinate MCP Server
  slug: acclinate
modified: '2026-10-06'
name: Acclinate
nav: Providers
network: true
overview: 'Acclinate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Clinical Trials, Health Equity, and Patient Recruitment.


  Acclinate''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acclinate/acclinate-2026-07-25T181448.png
security:
- kind: domain-security
  name: Acclinate Domain Security
  slug: acclinate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acclinate
tags:
- Company
- Health
- Clinical Trials
- Health Equity
- Patient Recruitment
- Artificial Intelligence
- Machine Learning
- Healthcare
- Diversity
website: https://acclinate.com/
---
