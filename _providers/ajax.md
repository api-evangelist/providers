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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.joinajax.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinajax.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.joinajax.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinajax.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinajax.com/legal/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.joinajax.com/legal/data-processing
- group: auth
  href: https://artifacts.apis.io/ajax/security/ajax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ajax-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ajax/terms/ajax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ajax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ajax/privacy/ajax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ajax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ajax/compliance/ajax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ajax-compliance.yml
- group: other
  href: https://artifacts.apis.io/ajax/eligibility/ajax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ajax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ajax/ai-preferences/ajax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ajax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ajax/data-license/ajax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ajax-data-license.yml
created: '2026-07-17'
description: Ajax is an AI-powered timekeeping platform built specifically for law firms. It automatically captures attorney work across applications, documents, emails, phone calls, and video meetings, then generates OCG-compliant, voice-matched time-entry narratives and syncs them with one click to practice-management and billing systems. Ajax integrates with SurePoint, Clio, MyCase, Filevine, PracticePanther, Centerbase, Actionstep, and Soluno, and positions itself around recovering otherwise-lost billable hours. The company is SOC 2 aligned, encrypts data in transit and at rest, does not train models on customer data, and enforces rolling data deletion. Ajax is a Bloomberg Beta portfolio company. As of this enrichment pass it exposes no public developer API, SDKs, or documentation surface — it is a product/SaaS company profile rather than an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ajax.png
layout: provider
modified: '2026-07-17'
name: Ajax
nav: Providers
network: true
overview: 'Ajax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Timekeeping, and Billing.


  Ajax''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.8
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
screenshot: https://apis.io/screenshots/ajax/ajax-2026-07-25T195508.png
security:
- kind: domain-security
  name: Ajax Domain Security
  slug: ajax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ajax
tags:
- Company
- Legal
- Legal Tech
- Timekeeping
- Billing
- Law Firms
- Artificial Intelligence
- Productivity
- Software-as-a-Service
website: https://www.joinajax.com/
---
