---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Benevity Agentic Access
  operation_count: 8
  slug: benevity-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: Create and manage locations (stores, franchises, offices) inside the Benevity ecosystem - address data, contact information, and tags - so multi-location organizations can attribute giving and volunte
  name: Benevity Location Services API
  slug: benevity-location-services-api
- baseURL: https://skyline.benevity.org
  baseurl_source: declared
  description: The Authorization API from Benevity — 1 operation(s) for authorization.
  name: Benevity Authorization API
  slug: benevity-authorization-api
- baseURL: https://skyline.benevity.org
  baseurl_source: declared
  description: The Causes API from Benevity — 1 operation(s) for causes.
  name: Benevity Causes API
  slug: benevity-causes-api
- baseURL: https://skyline.benevity.org
  baseurl_source: declared
  description: The Giving API from Benevity — 2 operation(s) for giving.
  name: Benevity Giving API
  slug: benevity-giving-api
- baseURL: https://skyline.benevity.org
  baseurl_source: declared
  description: The Receipts API from Benevity — 2 operation(s) for receipts.
  name: Benevity Receipts API
  slug: benevity-receipts-api
- baseURL: https://skyline.benevity.org
  baseurl_source: declared
  description: The Spark API from Benevity — 2 operation(s) for spark.
  name: Benevity Spark API
  slug: benevity-spark-api
artifact_total: 21
collections:
- collection_type: open
  name: Benevity Authorization API
  slug: open-benevity-authorization-api
- collection_type: open
  name: Benevity Authorization Causes API
  slug: open-benevity-causes-api
- collection_type: open
  name: Benevity Authorization Giving API
  slug: open-benevity-giving-api
- collection_type: open
  name: Benevity Authorization Receipts API
  slug: open-benevity-receipts-api
- collection_type: open
  name: Benevity Authorization Spark API
  slug: open-benevity-spark-api
- collection_type: open
  name: Benevity API
  slug: open-benevity
common:
- group: company
  title: ''
  type: Blog
  url: https://benevity.com/blog
- group: agent
  href: https://artifacts.apis.io/benevity/agentic-access/benevity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benevity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/benevity/security/benevity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benevity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benevity/security/benevity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benevity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benevity/security/benevity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benevity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benevity/authentication/benevity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benevity-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/benevity
- group: company
  title: ''
  type: Website
  url: https://benevity.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.benevity.org/
- group: commercial
  href: https://artifacts.apis.io/benevity/plans/benevity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benevity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/benevity/rate-limits/benevity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benevity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benevity/finops/benevity-finops.yml
  title: ''
  type: FinOps
  url: finops/benevity-finops.yml
- group: other
  href: https://artifacts.apis.io/benevity/compliance/benevity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/benevity-compliance.yml
created: '2026-07-03'
description: Benevity is a Calgary-based corporate purpose software platform for workplace giving, matching, grantmaking, and employee/customer volunteering. Its Giving API lets partners embed nonprofit-of-choice donations, optional matching, and charitable gift cards into e-commerce, banking, and rewards experiences; the Cause Search API exposes Benevity's vetted global nonprofit database; the Spark API lets existing Spark Employee Engagement clients surface giving and volunteering opportunities in other interfaces; and the Location Services API lets clients manage locations (stores, franchises, offices) inside the Benevity ecosystem. The API follows the RESTful/OpenAPI standard and is documented publicly at developer.benevity.org, but credentials are partner-gated - access requires requesting a demo/business relationship with Benevity rather than self-serve signup.
finops:
- has_sources: true
  method: generated
  name: Benevity Finops
  primary_unit: ''
  service_category: Corporate Social Responsibility / Workplace Giving Software
  slug: benevity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benevity.png
layout: provider
modified: '2026-10-06'
name: Benevity
nav: Providers
network: true
overview: 'Benevity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authorization API, Causes API, Giving API, and 3 more. Tagged areas include Corporate Social Responsibility, Workplace Giving, Donations, Volunteering, and Non-Profit.


  The Benevity catalog on APIs.io includes 1 Spectral governance ruleset.


  Benevity''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Benevity Plans Pricing
  plan_count: 1
  slug: benevity-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Benevity Rate Limits
  slug: benevity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Benevity API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: benevity-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/benevity/benevity-2026-07-25T202731.png
security:
- kind: authentication
  name: Benevity Authentication
  slug: benevity-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Benevity Domain Security
  slug: benevity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Benevity Vulnerability Disclosure
  slug: benevity-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Benevity Trust Center
  slug: benevity-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
slug: benevity
tags:
- Corporate Social Responsibility
- Workplace Giving
- Donations
- Volunteering
- Non-Profit
- Matching Gifts
- CSR
- ESG
website: https://benevity.com
---
