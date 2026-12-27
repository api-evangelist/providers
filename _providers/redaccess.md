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
  url: https://redaccess.io
- group: company
  title: ''
  type: Blog
  url: https://redaccess.io/blog/
- group: start
  title: ''
  type: SignUp
  url: https://info.redaccess.io/request-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redaccess.io/wp-content/uploads/2025/09/Terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redaccess.io/wp-content/uploads/2025/09/Privacy.pdf
- group: auth
  href: https://artifacts.apis.io/redaccess/security/redaccess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redaccess-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/redaccess/terms/redaccess-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redaccess-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redaccess/privacy/redaccess-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redaccess-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redaccess/eligibility/redaccess-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redaccess-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/redaccess/ai-preferences/redaccess-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/redaccess-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/redaccess/data-license/redaccess-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redaccess-data-license.yml
created: '2026-07-17'
description: Red Access (redaccess.io) is a cloud-based enterprise browsing and Secure Service Edge (SSE) security platform delivering agentless, browser-native protection — Zero Trust browsing, DLP, SWG, CASB, EDR-for-the-browser and GenAI security governance — without network rewrites or endpoint agents. Backed by Norwest Venture Partners and headquartered in New York, it was named a Leader in the 2025 GigaOm Radar for Secure Enterprise Browsing. As of this enrichment pass Red Access publishes no public API, developer portal, or OpenAPI surface; this profile carries the company identity and probed domain-security posture.
image: https://redaccess.io/wp-content/uploads/2025/08/logo-text.svg
layout: provider
modified: '2026-07-21'
name: Red Access
nav: Providers
network: true
overview: 'Red Access is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Secure Service Edge, and Browser Security.


  Red Access'' developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/redaccess/redaccess-2026-09-02T153143.png
security:
- kind: domain-security
  name: Red Access Domain Security
  slug: redaccess-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redaccess
tags:
- Company
- Security
- Cybersecurity
- Secure Service Edge
- Browser Security
- Zero Trust
- Data Loss Prevention
- SSE
website: https://redaccess.io
---
