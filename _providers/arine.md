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
  url: https://www.arine.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arine.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.arine.io/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.arine.io/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://arine.freshdesk.com/support/tickets/new
- group: start
  title: ''
  type: Login
  url: https://app.arine.io/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arine.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arine.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://blog.arine.io/hitrust
- group: design
  href: https://artifacts.apis.io/arine/conformance/arine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arine-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arine/security/arine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arine-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arine/llms/arine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arine-llms.txt
- group: operate
  title: ''
  type: ContactUs
  url: https://www.arine.io/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.arine.io/careers
- group: start
  title: ''
  type: Demo
  url: https://go.arine.io/request-a-demo
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/arine_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arinehealth
- group: commercial
  href: https://artifacts.apis.io/arine/terms/arine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arine/privacy/arine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arine/compliance/arine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arine-compliance.yml
- group: other
  href: https://artifacts.apis.io/arine/eligibility/arine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arine/data-license/arine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arine-data-license.yml
created: '2026-08-02'
description: 'Arine is a San Francisco-based healthcare technology company that operates an AI-driven medication intelligence and comprehensive medication management platform for health plans, government payors and risk-bearing provider organizations. The platform ingests pharmacy and medical claims, clinical, cost, quality, behavioral and social-determinants-of-health data, then applies machine learning and clinical decision logic to surface medication-related gaps in care and generate targeted, just-in-time interventions, member education materials and prescriber communications. Arine packages this as four solutions — LUMINATE (high-risk member management), RESONATE (prescriber analytics), ELEVATE (Star Ratings and quality improvement) and ELEVATE MTM (medication therapy management) — delivered as a SaaS portal running in AWS. The Arine Platform holds HITRUST Risk-based 2-year (r2) certification. Arine ships no public developer program: its API gateway at api.arine.io is closed to anonymous
  callers and its product documentation portal at docs.arine.io sits behind customer authentication, so no machine-readable API contract is publicly available.'
image: https://www.arine.io/hubfs/Arine%20Logos%20and%20Icons/Brand%20Marks/Favicon.png
layout: provider
modified: '2026-08-02'
name: Arine
nav: Providers
network: true
overview: 'Arine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medication Management, Pharmacy, and Artificial Intelligence.


  Arine''s developer surface includes documentation, engineering blog, support, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.9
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arine/arine-2026-08-07T161705.png
security:
- kind: domain-security
  name: Arine Domain Security
  slug: arine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arine
tags:
- Company
- Healthcare
- Medication Management
- Pharmacy
- Artificial Intelligence
- Clinical Decision Support
- Health Plans
- Population Health
- Value-Based Care
- Software-as-a-Service
website: https://www.arine.io/
---
