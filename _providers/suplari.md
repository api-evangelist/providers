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
  title: Microsoft
  type: ParentCompany
  url: https://apis.io/providers/microsoft/
- group: company
  title: ''
  type: Website
  url: https://suplari.com
- group: company
  title: ''
  type: Blog
  url: https://suplari.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suplari.com/utility-pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suplari.com/utility-pages/terms-of-use
- group: auth
  href: https://artifacts.apis.io/suplari/security/suplari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suplari-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/suplari/terms/suplari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suplari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suplari/privacy/suplari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suplari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suplari/eligibility/suplari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suplari-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suplari/ai-preferences/suplari-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suplari-ai-preferences.yml
created: '2026-07-17'
description: Suplari is an enterprise procurement intelligence platform that goes beyond spend analytics, using AI to clean, classify, and unify fragmented spend data across ERP, P2P, and spreadsheet sources. It delivers spend analytics, value orchestration, savings tracking, contract intelligence, and ESG intelligence, alongside procurement-specific AI agents (Suplari Worker, Assistant, and AI Studio) that integrate with SAP, Oracle, Workday, Coupa, Databricks, Snowflake, and Microsoft. Suplari was acquired by Microsoft in 2021. As of this enrichment pass the company publishes no public developer API, developer portal, or API documentation surface.
image: https://cdn.prod.website-files.com/6931b15c34e6fab404a3e331/698d7af2b6a92a6ed91c7b2c_1e59a6e5779e2e57bfde0471c6c985be_Suplari-logo-white.svg
layout: provider
modified: '2026-07-21'
name: Suplari
nav: Providers
network: true
overview: 'Suplari is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Procurement, Spend Management, and Spend Analytics.


  Suplari''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/suplari/suplari-2026-09-02T161300.png
security:
- kind: domain-security
  name: Suplari Domain Security
  slug: suplari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: suplari
tags:
- Company
- Developer Tools
- Procurement
- Spend Management
- Spend Analytics
- Procurement Intelligence
- Contract Intelligence
- AI Agents
- ESG
website: https://suplari.com
---
