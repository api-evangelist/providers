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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public machine-readable files Gravie posts on behalf of its plan sponsors under the CMS Transparency in Coverage rule (45 CFR 147.211). Files cover in-network negotiated rates for the Cigna and Cigna '
  name: Gravie Transparency in Coverage Machine-Readable Files
  slug: transparency-in-coverage
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gravie/security/gravie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gravie.com/compliance/transparency-in-coverage/
- group: operate
  title: ''
  type: Support
  url: https://www.gravie.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.gravie.com/perspectives/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gravie.com/feed/
- group: company
  title: ''
  type: NewsBlog
  url: https://www.gravie.com/news/
- group: other
  title: ''
  type: Podcast
  url: https://www.gravie.com/podcast/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravieinc
- group: company
  title: ''
  type: Careers
  url: https://www.gravie.com/careers/
- group: start
  title: ''
  type: Login
  url: https://member.gravie.com/login
- group: start
  title: ''
  type: EmployerPortal
  url: https://employer.gravie.com/
- group: start
  title: ''
  type: ProviderPortal
  url: https://gravie-mesa.javelinaweb.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gravie.com/compliance/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gravie.com/compliance/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.gravie.com/compliance/
- group: other
  title: ''
  type: TransparencyInCoverage
  url: https://www.gravie.com/compliance/transparency-in-coverage/
- group: other
  title: ''
  type: Glossary
  url: https://www.gravie.com/compliance/glossary/
- group: other
  title: ''
  type: Licensing
  url: https://www.gravie.com/compliance/gravie-licensing/
- group: commercial
  title: ''
  type: LegalNotices
  url: https://www.gravie.com/compliance/legal-notices/
- group: other
  title: ''
  type: ProviderDirectory
  url: https://www.gravie.com/find-providers/
- group: design
  href: https://artifacts.apis.io/gravie/conformance/gravie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gravie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gravie/llms/gravie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravie-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gravie/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gogravie
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/gravie/id1626358793
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/gravie_stock/
- group: commercial
  href: https://artifacts.apis.io/gravie/terms/gravie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gravie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gravie/privacy/gravie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gravie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gravie/eligibility/gravie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gravie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gravie/ai-preferences/gravie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gravie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gravie/data-license/gravie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gravie-data-license.yml
created: '2026-08-01'
description: Gravie is a Minneapolis, Minnesota health benefits company founded in 2013 that designs and administers health plans for small and midsize employers. Its flagship product, Comfort, is a level-funded group health plan with zero deductibles and zero copays on most common healthcare services (preventive and primary care, specialist visits, labs and imaging, generic prescriptions and virtual care), paired with Gravie ICHRA (Individual Coverage Health Reimbursement Arrangement) administration, Gravie Pay for out-of-pocket cost financing, Gravie Care member navigation, and a pharmacy benefit. Gravie acts as a third-party administrator on top of partner provider networks (Aetna Signature Administrators, Cigna, Cigna OAP, HPS/Paymedix, and historically PreferredOne), settling claims under payer IDs GRV01 and 62308. Gravie publishes no public developer program or documented API; its machine-readable public surface is the CMS Transparency in Coverage in-network rate and allowed-amount
  files it posts on behalf of plan sponsors, alongside member, employer and provider portals and native iOS/Android member apps served from a private api.gravie.com backend.
image: https://www.gravie.com/wp-content/uploads/2023/03/gravie-logo-green.svg
layout: provider
modified: '2026-08-01'
name: Gravie
nav: Providers
network: true
overview: 'Gravie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Health Benefits, Employee Benefits, and Third-Party Administrator.


  Gravie''s developer surface includes documentation, support, engineering blog, and 29 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravie/gravie-2026-08-07T165837.png
security:
- kind: domain-security
  name: Gravie Domain Security
  slug: gravie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravie
tags:
- Company
- Health Insurance
- Health Benefits
- Employee Benefits
- Third-Party Administrator
- ICHRA
- Level Funded
- Transparency In Coverage
- Machine-Readable Files
- Healthcare
- Insurance
- Regulatory
website: https://www.gravie.com/
---
