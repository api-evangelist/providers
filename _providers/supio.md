---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/supio/plans/supio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supio-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://supio.com
- group: build
  title: ''
  type: Integrations
  url: https://supio.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://supio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://supio.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://supio.com/pricing
- group: start
  title: ''
  type: Login
  url: https://portal.supio.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supio.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supio.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/supio/security/supio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supio-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://supio.com/security
- group: auth
  href: https://artifacts.apis.io/supio/security/supio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/supio/terms/supio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supio/privacy/supio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supio/compliance/supio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supio-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/supio/data-license/supio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supio-data-license.yml
created: '2026-07-17'
description: Supio is an agentic legal AI platform built for plaintiff and personal-injury law firms, supporting a case from intake to verdict. Its Supio Agent automates labor-intensive legal work — case intake, medical-record analysis and medical chronologies (MedChrons), demand-letter drafting, case-economics analysis, and litigation document drafting — and adds firm-level intelligence across cases. Supio publishes no public developer portal or OpenAPI, but offers a customer-available API for building custom integrations, dashboards, and workflows on the structured case data it generates, and integrates with case management systems (Litify, SmartAdvocate, CasePeer, MyCase, Smokeball), document stores (Box, Dropbox, OneDrive, SharePoint), and Westlaw via a Thomson Reuters partnership. The platform is SOC 2 Type II certified and HIPAA, PHIPA, and GDPR compliant.
image: https://cdn.prod.website-files.com/67d1d6c69cd4d82353e58909/67d1ed2a1e365f124506b257_apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Supio
nav: Providers
network: true
overview: 'Supio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and AI Agents.


  Supio''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
plans:
- name: Supio Plans Pricing
  plan_count: 2
  slug: supio-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supio/supio-2026-09-02T161259.png
security:
- kind: domain-security
  name: Supio Domain Security
  slug: supio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Supio Trust Center
  slug: supio-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: supio
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- AI Agents
- Personal Injury
- Document Automation
- Case Management
website: https://supio.com
---
