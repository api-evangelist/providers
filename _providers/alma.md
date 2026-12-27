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
  url: https://www.tryalma.com
- group: company
  title: ''
  type: About
  url: https://www.tryalma.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.tryalma.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryalma.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.tryalma.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.tryalma.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tryalma.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tryalma.com/customer-hub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryalma.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryalma.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/tryalma
- group: company
  title: ''
  type: Partnerships
  url: https://www.tryalma.com/partnerships
- group: agent
  href: https://artifacts.apis.io/alma/llms/alma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alma-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.tryalma.com/enterprise
- group: design
  href: https://artifacts.apis.io/alma/conformance/alma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alma-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alma/security/alma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alma-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/alma/terms/alma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alma/privacy/alma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alma/compliance/alma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alma-compliance.yml
- group: other
  href: https://artifacts.apis.io/alma/eligibility/alma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alma/ai-preferences/alma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alma/data-license/alma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alma-data-license.yml
created: '2026-07-17'
description: Alma is a technology-enabled U.S. immigration law firm for companies and individuals, combining licensed immigration attorneys with a platform that learns from every case it files. Alma takes end-to-end ownership of the employment-based immigration process — from initial assessment through approval — across temporary work visas (E-2, E-3, H-1B, L-1A, L-1B, O-1A, O-1B, TN) and employment-based green cards (EB-1A, EB-1B, EB-1C, EB-2 NIW, EB-2 PERM, EB-3). For employers it offers a case-management platform with real-time visibility, LCA/compliance tooling, spend forecasting, SSO, and HRIS/ATS integrations (Workday, ADP, BambooHR, UKG, and more). Alma publishes no public developer API; system integration is delivered through its enterprise plan on SOC 2 Type II infrastructure. This profile was surfaced via VC-portfolio discovery and enriched by the API Evangelist pipeline.
image: https://cdn.prod.website-files.com/67899ab4e6c7ecc71a7add09/67aa309974787a9771a7dbe8_graphurl-image.png
layout: provider
modified: '2026-07-18'
name: Alma
nav: Providers
network: true
overview: 'Alma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immigration, Legal, Legal Tech, and Visa.


  Alma''s developer surface includes engineering blog, pricing, signup flow, support, and 18 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alma/alma-2026-07-25T195730.png
security:
- kind: domain-security
  name: Alma Domain Security
  slug: alma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alma
tags:
- Company
- Immigration
- Legal
- Legal Tech
- Visa
- Global Mobility
- Compliance
- Immigration Software
website: https://www.tryalma.com
---
