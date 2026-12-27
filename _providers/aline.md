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
  href: https://artifacts.apis.io/aline/plans/aline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aline-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aline.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aline.co/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.aline.co/en/
- group: operate
  title: ''
  type: Support
  url: https://docs.aline.co/en/
- group: company
  title: ''
  type: Blog
  url: https://aline.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aline.co/pricing-plans
- group: start
  title: ''
  type: SignUp
  url: https://app.aline.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.aline.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aline.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aline.co/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.aline.co/changelog
- group: operate
  href: https://artifacts.apis.io/aline/changelog/aline-changelog.yml
  title: Aline Changelog (captured)
  type: ChangeLog
  url: changelog/aline-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aline.co/
- group: auth
  href: https://artifacts.apis.io/aline/security/aline-trust-center.yml
  title: Aline Trust Center (captured)
  type: TrustCenter
  url: security/aline-trust-center.yml
- group: auth
  title: SOC 2 (Aline Trust Center)
  type: Compliance
  url: https://trust.aline.co/
- group: auth
  href: https://artifacts.apis.io/aline/security/aline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aline-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aline/terms/aline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aline/privacy/aline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aline/compliance/aline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aline-compliance.yml
- group: other
  href: https://artifacts.apis.io/aline/eligibility/aline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aline/ai-preferences/aline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aline/data-license/aline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aline-data-license.yml
created: '2026-07-17'
description: Aline is a legal AI platform that automates contract lifecycle management (CLM) for in-house legal, legal operations, procurement, finance, and sales/RevOps teams. Its "legal grade AI" drafts and redlines agreements, runs iterative "redlines on redlines" negotiation editing, analyzes and reports across large contract repositories, and includes AlineSign electronic signatures plus agentic AI intake and cross-departmental workflows. Aline syncs documents from Google Drive, SharePoint, Dropbox, and Box, and is a Techstars-backed company. This profile was enriched from Aline's public product surface; Aline publishes no public developer API, so this repo captures its identity, changelog, trust center, and domain-security posture rather than API artifacts.
image: https://cdn.prod.website-files.com/67b5d38af90e47df033a2b59/69c58b92c6460c25990e524b_OG%20Image.png
layout: provider
modified: '2026-07-17'
name: Aline
nav: Providers
network: true
overview: 'Aline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Legal AI, and Contract Lifecycle Management.


  Aline''s developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, and 17 more developer resources.'
plans:
- name: Aline Plans Pricing
  plan_count: 2
  slug: aline-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 24.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aline/aline-2026-07-25T195622.png
security:
- kind: domain-security
  name: Aline Domain Security
  slug: aline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aline Trust Center
  slug: aline-trust-center
  summary_line: SOC 2
slug: aline
tags:
- Company
- Legal
- Legal Tech
- Legal AI
- Contract Lifecycle Management
- Contract Management
- E-Signature
- Artificial Intelligence
- Workflow Automation
website: https://aline.co/
---
