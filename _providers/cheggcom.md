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
- group: company
  title: ''
  type: Website
  url: http://www.chegg.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.chegg.com/
- group: company
  title: ''
  type: Blog
  url: https://www.chegg.com/press/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chegg.com/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chegg.com/privacypolicy/
- group: auth
  href: https://artifacts.apis.io/cheggcom/security/cheggcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheggcom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cheggcom/terms/cheggcom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cheggcom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cheggcom/privacy/cheggcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cheggcom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cheggcom/eligibility/cheggcom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cheggcom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cheggcom/ai-preferences/cheggcom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cheggcom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cheggcom/data-license/cheggcom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cheggcom-data-license.yml
created: '2026-07-17'
description: Chegg, Inc. is a US-based education technology company that provides direct-to-student learning services on a subscription basis, including homework and expert Q&A help, step-by-step textbook and problem solutions, textbook rental and purchase, online tutoring, writing and citation tools, math and science solvers, and AI-assisted study support. Surfaced as a portfolio company of Insight Partners and added to the API Evangelist network for enrichment. As of this enrichment pass Chegg publishes a consumer web and mobile product but no public developer portal, documented API, OpenAPI specification, SDKs, or MCP server; this profile therefore captures its public web identity and domain-security posture only.
image: https://www.google.com/s2/favicons?domain=chegg.com&sz=128
layout: provider
modified: '2026-07-18'
name: Chegg.com
nav: Providers
network: true
overview: 'Chegg.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Learning, and Students.


  Chegg.com''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheggcom/cheggcom-2026-10-11T184344.png
security:
- kind: domain-security
  name: Chegg.com Domain Security
  slug: cheggcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cheggcom
tags:
- Company
- Education
- EdTech
- Learning
- Students
- Homework Help
- Tutoring
- Textbooks
website: http://www.chegg.com/
---
