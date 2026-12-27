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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://americanoperator.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://americanoperator.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://americanoperator.com/legal
- group: operate
  title: ''
  type: Support
  url: https://americanoperator.com/get-involved
- group: auth
  href: https://artifacts.apis.io/american-operator/security/american-operator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-operator-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/american-operator/terms/american-operator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/american-operator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/american-operator/privacy/american-operator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/american-operator-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/american-operator/eligibility/american-operator-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/american-operator-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/american-operator/ai-preferences/american-operator-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/american-operator-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/american-operator/data-license/american-operator-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/american-operator-data-license.yml
created: '2026-07-17'
description: American Operator acquires small businesses from retiring owners and pairs them with vetted operators through an operate-to-own model, where operators begin with a 10% stake on day one and follow a defined path to majority ownership. The company runs an "Exit Confidently" program that gives retiring owners all-cash closes, and supports its operators with hands-on guidance, industry advisors, and a governance structure. Backed by 8vc, American Operator publishes a marketing and applicant website but exposes no public API, developer portal, SDK, or documentation surface as of this profile.
image: https://framerusercontent.com/assets/mlsUP9bfsqq30bNyS29VisOteJg.jpg
layout: provider
modified: '2026-07-17'
name: American Operator
nav: Providers
network: true
overview: 'American Operator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Small Business, Business Acquisition, Ownership Transition, and Operate to Own.


  American Operator''s developer surface includes support and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/american-operator/american-operator-2026-07-25T200046.png
security:
- kind: domain-security
  name: American Operator Domain Security
  slug: american-operator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: american-operator
tags:
- Company
- Small Business
- Business Acquisition
- Ownership Transition
- Operate to Own
- Private Equity
- 8vc
website: https://americanoperator.com
---
