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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/binti/security/binti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://binti.com
- group: company
  title: ''
  type: Blog
  url: https://binti.com/binti-blog/
- group: company
  title: ''
  type: News
  url: https://binti.com/news/
- group: operate
  title: ''
  type: Support
  url: https://binti.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://binti.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.binti.com/
- group: auth
  href: https://artifacts.apis.io/binti/security/binti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/binti-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.binti.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://binti.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://binti.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://family.binti.com/users/login
- group: start
  title: ''
  type: SignUp
  url: https://binti.com/request-demo/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/binti-family
- group: company
  title: ''
  type: Careers
  url: https://binti.com/careers/
- group: commercial
  href: https://artifacts.apis.io/binti/terms/binti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binti/privacy/binti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/binti/compliance/binti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/binti-compliance.yml
- group: other
  href: https://artifacts.apis.io/binti/eligibility/binti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/binti/ai-preferences/binti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/binti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/binti/data-license/binti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binti-data-license.yml
created: '2026-07-17'
description: Binti builds cloud-based, mobile-friendly software for child welfare and foster care agencies, offered as a modular Comprehensive Child Welfare Information System (CCWIS) covering licensing, placements, case management, intake, investigations, eligibility, payments, and family finding & engagement. Since 2017 it has scaled to serve over 450 government agencies across 34 states and Washington, DC, including statewide implementations, and supports roughly half of the nation's child welfare system. Binti exposes a private, bi-directional integration API so agencies can connect its modules to their existing systems of record; the platform is HIPAA-compliant with a Vanta-hosted Trust Center. Binti is headquartered in Oakland, California and is a portfolio company of Cowboy Ventures. This profile was enriched by the API Evangelist pipeline.
image: https://avatars.githubusercontent.com/u/6666946?v=4
layout: provider
modified: '2026-07-18'
name: Binti
nav: Providers
network: true
overview: 'Binti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Child Welfare, Foster Care, and Government.


  Binti''s developer surface includes engineering blog, product news, support, changelog, signup flow, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.09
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binti/binti-2026-07-25T203015.png
security:
- kind: domain-security
  name: Binti Domain Security
  slug: binti-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Binti Trust Center
  slug: binti-trust-center
  summary_line: HIPAA, SOC 2 Type II
slug: binti
tags:
- Company
- GovTech
- Child Welfare
- Foster Care
- Government
- Case Management
- Social Services
- CCWIS
website: https://binti.com
---
