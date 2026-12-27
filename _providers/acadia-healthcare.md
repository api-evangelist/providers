---
access_model:
  confidence: high
  gated: private
  gated_source:
  - apis
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An API gateway host operated by Acadia Healthcare, not a published API product. Probed 2026-08-29: api.acadiahealthcare.com resolves by CNAME to w5rrqr.usa-e2.cloudhub.io (MuleSoft CloudHub, US-East-2'
  name: Acadia Healthcare API Gateway
  provenance: unpublished
  slug: acadia-healthcare-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/acadia-healthcare/hosts/acadia-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acadia-healthcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/acadia-healthcare/vendors/acadia-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acadia-healthcare-vendors.yml
- group: build
  href: https://artifacts.apis.io/acadia-healthcare/packages/acadia-healthcare-packages.yml
  title: ''
  type: SDKs
  url: packages/acadia-healthcare-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acadia-healthcare/plans/acadia-healthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acadia-healthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acadia-healthcare/rate-limits/acadia-healthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acadia-healthcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acadia-healthcare/finops/acadia-healthcare-finops.yml
  title: ''
  type: FinOps
  url: finops/acadia-healthcare-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.acadiahealthcare.com
- group: company
  title: ''
  type: Blog
  url: https://www.acadiahealthcare.com/about/news-media-events/
- group: operate
  title: ''
  type: Support
  url: https://www.acadiahealthcare.com/about/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acadiahealthcare.com/about/privacy-practices/online-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acadiahealthcare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acadia-healthcare
- group: auth
  href: https://artifacts.apis.io/acadia-healthcare/security/acadia-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acadia-healthcare-domain-security.yml
- group: build
  href: https://artifacts.apis.io/acadia-healthcare/packages/acadia-healthcare-packages.yml
  title: ''
  type: Packages
  url: packages/acadia-healthcare-packages.yml
- group: design
  href: https://artifacts.apis.io/acadia-healthcare/conformance/acadia-healthcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acadia-healthcare-conformance.yml
- group: other
  href: https://artifacts.apis.io/acadia-healthcare/privacy/acadia-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acadia-healthcare-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Acadia Healthcare operates as a behavioral-health provider with no published API product; the MuleSoft gateway at api.acadiahealthcare.com returns 404 for all anonymous paths.
  evidence:
  - status: 404
    url: https://api.acadiahealthcare.com/openapi.json
  - status: 404
    url: https://api.acadiahealthcare.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: 'Acadia Healthcare Company, Inc. (NASDAQ: ACHC) is a Franklin, Tennessee-based Fortune 1000 behavioral healthcare provider operating a national network of acute inpatient psychiatric hospitals, specialty substance use disorder treatment facilities, residential treatment centers, and outpatient comprehensive treatment clinics across the United States. It is a clinical services operator rather than a software company: as of August 2026 it publishes no developer portal, no API reference, and no machine-readable contract of any kind. A MuleSoft CloudHub gateway is deployed at api.acadiahealthcare.com, but every anonymous path on it returns an empty-body HTTP 404, and the developer host previously recorded here (developer.acadiahealthcare.com) does not resolve. Not to be confused with Acadia Pharmaceuticals (NASDAQ: ACAD), an unrelated company.'
finops:
- has_sources: true
  method: generated
  name: Acadia Healthcare Finops
  primary_unit: ''
  service_category: Behavioral Health Services
  slug: acadia-healthcare-finops
  template: false
image: /assets/icons/acadia-healthcare.png
layout: provider
modified: '2026-08-29'
name: Acadia Healthcare
nav: Providers
network: true
overview: 'Acadia Healthcare publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Behavioral Health, Mental Health, Substance Use Treatment, Healthcare Providers, and Hospitals.


  Acadia Healthcare''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Acadia Healthcare Plans Pricing
  plan_count: 0
  slug: acadia-healthcare-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Acadia Healthcare Rate Limits
  slug: acadia-healthcare-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 12.1
      score: 8.5
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acadia-healthcare/acadia-healthcare-2026-08-07T160746.png
security:
- kind: authentication
  name: Acadia Healthcare Authentication
  slug: acadia-healthcare-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Acadia Healthcare Domain Security
  slug: acadia-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acadia-healthcare
tags:
- Behavioral Health
- Mental Health
- Substance Use Treatment
- Healthcare Providers
- Hospitals
- Fortune 1000
website: https://www.acadiahealthcare.com
---
