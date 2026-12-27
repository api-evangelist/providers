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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/affinity-credit-union/security/affinity-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affinity-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.affinitycu.ca/
- group: operate
  title: ''
  type: Support
  url: https://www.affinitycu.ca/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.affinitycu.ca/privacy/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.affinitycu.ca/legal
- group: auth
  title: ''
  type: Security
  url: https://www.affinitycu.ca/security
- group: company
  title: ''
  type: Blog
  url: https://www.affinitycu.ca/meet-affinity/news
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/affinity-credit-union
- group: commercial
  href: https://artifacts.apis.io/affinity-credit-union/terms/affinity-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affinity-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affinity-credit-union/privacy/affinity-credit-union-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affinity-credit-union-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affinity-credit-union/eligibility/affinity-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affinity-credit-union-eligibility.yml
created: '2026-07-23'
description: Affinity Credit Union is a member-owned financial cooperative headquartered in Saskatoon, Saskatchewan, Canada. Formed in 2005 through the amalgamation of several Saskatchewan credit unions, it is the largest credit union in Saskatchewan and among the ten largest in Canada, with roughly CAD 9.6 billion in managed assets and a province-wide branch and advice-centre network serving personal and business members. As a provincially regulated cooperative under its "Banking on Values" mandate, members democratically own and govern the institution. Affinity exposes NO first-party public developer API or developer portal; digital and core banking are delivered through banking-technology providers (the credit-union system's Central 1 rails), and third-party consumer data access today is aggregator/screen-scraping based. Affinity is a stated supporter of the credit-union-system "Open Banking Solution" delivered by Caspian One under the Large Credit Union Coalition, positioning it for
  Canada's legislated-but-not-yet-operational Consumer-Driven Banking framework (FCAC).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Affinity Credit Union
nav: Providers
network: true
overview: 'Affinity Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Affinity Credit Union''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affinity-credit-union/affinity-credit-union-2026-07-25T181740.png
security:
- kind: domain-security
  name: Affinity Credit Union Domain Security
  slug: affinity-credit-union-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: affinity-credit-union
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Saskatchewan
- Consumer-Driven Banking
- Open Banking
website: https://www.affinitycu.ca/
---
