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
api_count: 1
apis:
- description: Rainwalk's white-label / embedded pet insurance API, used by partners to embed quoting, enrollment, and policy management directly into their own websites and point-of-sale systems. The API is a priva
  name: Rainwalk Embedded Pet Insurance API
  slug: rainwalk-embedded-pet-insurance-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://rainwalkpetinsurance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rainwalkpetinsurance.com/partner/
- group: start
  title: ''
  type: SignUp
  url: https://quoting.rainwalk.io/
- group: start
  title: ''
  type: Login
  url: https://insured.rainwalk.io/
- group: operate
  title: ''
  type: Support
  url: mailto:help@rainwalk.io
- group: company
  title: ''
  type: Blog
  url: https://rainwalkpetinsurance.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rainwalkpetinsurance.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rainwalkpetinsurance.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/rainwalk-technology/security/rainwalk-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainwalk-technology-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rainwalk-technology/terms/rainwalk-technology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainwalk-technology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rainwalk-technology/privacy/rainwalk-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rainwalk-technology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rainwalk-technology/eligibility/rainwalk-technology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainwalk-technology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rainwalk-technology/ai-preferences/rainwalk-technology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rainwalk-technology-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rainwalk-technology/data-license/rainwalk-technology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rainwalk-technology-data-license.yml
created: '2026-07-17'
description: Rainwalk Technology is a white-label, embedded pet insurance provider founded in 2018 and based in Columbia, South Carolina. Rainwalk lets partners such as shelters, breeders, veterinary practices, and consumer platforms launch and distribute accident-and-illness pet insurance directly at the point of sale through its APIs and hosted quoting/enrollment flows, keeping partners in control of the customer experience. Coverage includes accidents, illnesses, diagnostics, surgery, and medications, with hassle-free reimbursements and free virtual vet consultations. The company operates a partner/embedded API surface (api.rainwalk.io) plus hosted quoting, insured, and agent portals, and is backed by Techstars Ventures, ManchesterStory, Insurtech Gateway, Bridge Capital, and Seaplane Ventures. Rainwalk was added to the API Evangelist network as a Techstars portfolio company and enriched via the pipeline.
image: https://rainwalkpetinsurance.com/wp-content/uploads/2023/02/cropped-favicon-32x32.png
layout: provider
modified: '2026-07-20'
name: Rainwalk Technology
nav: Providers
network: true
overview: 'Rainwalk Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Pet Insurance, Embedded Insurance, and Insurtech.


  Rainwalk Technology''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rainwalk-technology/rainwalk-technology-2026-09-02T152823.png
security:
- kind: domain-security
  name: Rainwalk Technology Domain Security
  slug: rainwalk-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rainwalk-technology
tags:
- Company
- Insurance
- Pet Insurance
- Embedded Insurance
- Insurtech
- White Label
- Partner API
website: https://rainwalkpetinsurance.com/
---
