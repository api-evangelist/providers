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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.amboss.com/us
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.amboss.com/us/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.amboss.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amboss.com/us/pricing
- group: start
  title: ''
  type: SignUp
  url: https://next.amboss.com/us/registration
- group: start
  title: ''
  type: Login
  url: https://next.amboss.com/us/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amboss.com/us/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amboss.com/us/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.amboss.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amboss-mededu
- group: auth
  title: ''
  type: Security
  url: https://www.amboss.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/amboss/well-known/amboss-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amboss-security.txt
- group: agent
  href: https://artifacts.apis.io/amboss/well-known/amboss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amboss-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amboss/security/amboss-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amboss-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amboss/security/amboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amboss-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/amboss/terms/amboss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amboss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amboss/privacy/amboss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amboss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amboss/eligibility/amboss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amboss-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amboss/ai-preferences/amboss-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amboss-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amboss/data-license/amboss-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amboss-data-license.yml
created: '2026-07-17'
description: AMBOSS is a Berlin-based (AMBOSS SE) digital medical knowledge platform used by medical students, physicians, educators, and healthcare institutions worldwide. It combines a physician-authored medical library, exam-style Qbanks with AI-powered analytics, and a point-of-care clinical reference tool, plus AI features (LiSA) for evidence-based clinical decision support. AMBOSS sells consumer memberships and institutional licenses to medical schools, residency programs, and hospitals. It is a Partech portfolio company. This profile was enriched from AMBOSS' public web and security surface; the medical platform publishes no public developer API (its amboss-mededu GitHub org hosts internal tooling), so this repo carries identity and security artifacts rather than API specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amboss.png
layout: provider
modified: '2026-10-06'
name: AMBOSS
nav: Providers
network: true
overview: 'AMBOSS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Education, Medical Knowledge, and Clinical Reference.


  AMBOSS''s developer surface includes engineering blog, pricing, signup flow, support, and 16 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amboss/amboss-2026-07-25T200032.png
security:
- kind: domain-security
  name: AMBOSS Domain Security
  slug: amboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AMBOSS Vulnerability Disclosure
  slug: amboss-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: amboss
tags:
- Company
- Healthcare
- Medical Education
- Medical Knowledge
- Clinical Reference
- Physicians
- EdTech
website: https://www.amboss.com/
---
