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
- group: auth
  href: https://artifacts.apis.io/eve/security/eve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eve.legal/
- group: company
  title: ''
  type: Blog
  url: https://www.eve.legal/blog
- group: start
  title: ''
  type: Login
  url: https://app.eve.legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eve.legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eve.legal/eve-enterprise-terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.eve.legal/security-and-compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.eve.legal/trust
- group: commercial
  href: https://artifacts.apis.io/eve/terms/eve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eve/privacy/eve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eve/compliance/eve-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eve-compliance.yml
- group: other
  href: https://artifacts.apis.io/eve/eligibility/eve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eve/ai-preferences/eve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eve-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eve/data-license/eve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eve-data-license.yml
created: '2026-07-17'
description: Eve (branded EveOS) is an AI operating system purpose-built for plaintiff and personal-injury law firms, founded in 2023 and headquartered in San Mateo, California. The platform works alongside attorneys across the entire case lifecycle - intake and lead qualification, document and medical-record review, medical chronology generation, case and risk analysis, damages calculation, and case management - bringing every case, attorney, and dollar into one place. Eve integrates with practice-management systems such as Clio, is SOC 2 Type 2 certified and HIPAA compliant, and is backed by Andreessen Horowitz (a16z), Lightspeed Venture Partners, and Menlo Ventures. Eve is a closed SaaS product and does not currently publish a public developer API, SDK, or developer portal.
image: https://app.eve.legal/eve_logo_icon_192.png
layout: provider
modified: '2026-07-19'
name: Eve
nav: Providers
network: true
overview: 'Eve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal AI, Legal Tech, and Personal Injury.


  Eve''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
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
screenshot: https://apis.io/screenshots/eve/eve-2026-07-25T213711.png
security:
- kind: domain-security
  name: Eve Domain Security
  slug: eve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Eve Trust Center
  slug: eve-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: eve
tags:
- Company
- Legal
- Legal AI
- Legal Tech
- Personal Injury
- Case Management
- Artificial Intelligence
- Document Review
- Software-as-a-Service
website: https://www.eve.legal/
---
