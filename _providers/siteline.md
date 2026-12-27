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
  url: https://siteline.com
- group: company
  title: ''
  type: Blog
  url: https://www.siteline.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.siteline.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.siteline.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siteline.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siteline.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siteline.com
- group: agent
  href: https://artifacts.apis.io/siteline/llms/siteline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siteline-llms.txt
- group: agent
  href: https://artifacts.apis.io/siteline/well-known/siteline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siteline-well-known.yml
- group: design
  href: https://artifacts.apis.io/siteline/lifecycle/siteline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siteline-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/siteline/security/siteline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siteline-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/siteline/terms/siteline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siteline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siteline/privacy/siteline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siteline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/siteline/eligibility/siteline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siteline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siteline/ai-preferences/siteline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siteline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siteline/data-license/siteline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siteline-data-license.yml
created: '2026-07-17'
description: Siteline is billing and accounts receivable software built specifically for commercial subcontractors (trade contractors). It centralizes pay applications (including AIA G702/G703 progress billing), lien waivers, lien rights, compliance documents, change orders, collections, and A/R reporting in one workflow, replacing the spreadsheets, PDFs, and GC payment-portal logins that AP/AR teams juggle every month. Siteline integrates with construction accounting systems (Sage, Foundation, Viewpoint/Vista, Spectrum, QuickBooks, Acumatica, Sage Intacct, NetSuite, CMiC, and others) and with GC payment portals (Textura, GCPay, Procore Pay) so billing data flows without double entry. Founded in 2019 by Claire Wilson and Gloria Lin, backed by Menlo Ventures and First Round Capital; subcontractors have billed over $10B across 200,000+ projects on the platform. Siteline publishes no public developer API — integrations are managed connections rather than a self-serve API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/siteline.png
layout: provider
modified: '2026-07-21'
name: Siteline
nav: Providers
network: true
overview: 'Siteline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Billing, Payments, and Accounts Receivable.


  Siteline''s developer surface includes engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/siteline/siteline-2026-09-02T155656.png
security:
- kind: domain-security
  name: Siteline Domain Security
  slug: siteline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: siteline
tags:
- Company
- Construction
- Billing
- Payments
- Accounts Receivable
- Subcontractors
- Lien Waivers
- Compliance
- Construction Fintech
- Software-as-a-Service
website: https://siteline.com
---
