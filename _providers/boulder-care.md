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
- group: auth
  href: https://artifacts.apis.io/boulder-care/security/boulder-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boulder-care-domain-security.yml
- group: design
  href: https://artifacts.apis.io/boulder-care/conformance/boulder-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boulder-care-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.boulder.care/
- group: company
  title: ''
  type: About
  url: https://www.boulder.care/about
- group: company
  title: ''
  type: Blog
  url: https://www.boulder.care/blog
- group: operate
  title: ''
  type: Support
  url: https://www.boulder.care/support
- group: operate
  title: ''
  type: Contact
  url: https://www.boulder.care/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.boulder.care/faqs
- group: start
  title: ''
  type: SignUp
  url: https://www.boulder.care/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.boulder.care/self-pay
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boulder.care/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boulder.care/legal/platform-privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.boulder.care/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bouldercare
- group: company
  title: ''
  type: Partners
  url: https://www.boulder.care/partners
- group: company
  title: ''
  type: Careers
  url: https://www.boulder.care/careers
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.boulder.care/services
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boulder
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/boulder-care/id1437606990
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=bouldercare.patient
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/boulder-care_stock/
- group: agent
  href: https://artifacts.apis.io/boulder-care/llms/boulder-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boulder-care-llms.txt
- group: commercial
  href: https://artifacts.apis.io/boulder-care/terms/boulder-care-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boulder-care-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boulder-care/privacy/boulder-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boulder-care-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boulder-care/eligibility/boulder-care-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boulder-care-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boulder-care/ai-preferences/boulder-care-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boulder-care-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boulder-care/data-license/boulder-care-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boulder-care-data-license.yml
coverage:
  checked: '2026-08-08'
  detail: Boulder Care ships software only as an end-user patient app — its 156-URL sitemap contains no developer, docs, API or integration page, and the only machine API on any host is an undocumented Apollo GraphQL endpoint at the root of api.boulder.care that serves the mobile app and refuses introspection with INTROSPECTION_DISABLED.
  evidence:
  - status: 404
    url: https://www.boulder.care/developers
  - status: 404
    url: https://www.boulder.care/openapi.json
  - status: 404
    url: https://www.boulder.care/llms.txt
  - status: 404
    url: https://www.boulder.care/.well-known/security.txt
  - status: 400
    url: https://api.boulder.care/
  - status: 200
    url: https://api.boulder.care/health
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: 'Boulder Care is a Portland, Oregon telehealth provider founded in 2017 by Stephanie Strong that delivers evidence-based outpatient treatment for opioid and alcohol use disorder entirely through a mobile app. Participants connect to a collaborative care team — addiction medicine clinicians, peer recovery specialists and care coordinators — over secure video and messaging, and are prescribed medications for addiction treatment including buprenorphine/naloxone (Suboxone), naltrexone (Revia, Vivitrol) and acamprosate (Campral). The company focuses on Medicaid beneficiaries and other historically underserved populations, contracts with health plans, health systems, employers and correctional and jail-based referral partners, and has served more than 12,000 participants across states including Oregon, Washington, Colorado, North Carolina, New Mexico, Ohio and Michigan. Boulder Care raised a $35M Series C in 2024 led by Advance Venture Partners. It ships software only as an end-user
  patient product: there is no developer portal, no published API documentation, no SDK and no machine-readable specification anywhere on its public surface.'
image: https://cdn.prod.website-files.com/61a529f90d9568244b6f6716/621d5fdca5956ee9ec3de8c2_logo_primary_light.svg
layout: provider
modified: '2026-08-08'
name: Boulder Care
nav: Providers
network: true
overview: 'Boulder Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Behavioral Health, and Addiction Treatment.


  Boulder Care''s developer surface includes engineering blog, support, FAQ, signup flow, pricing, legal docs, and 21 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    base: 19.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boulder-care/boulder-care-2026-09-02T144939.png
security:
- kind: domain-security
  name: Boulder Care Domain Security
  slug: boulder-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boulder-care
tags:
- Company
- Healthcare
- Telehealth
- Behavioral Health
- Addiction Treatment
- Substance Use Disorder
- Digital Health
- Medicaid
- Virtual Care
- Mobile Health
website: https://www.boulder.care/
---
