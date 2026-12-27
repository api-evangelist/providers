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
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/halliburton/well-known/halliburton-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halliburton-well-known.yml
- group: other
  href: https://artifacts.apis.io/halliburton/hosts/halliburton-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halliburton-hosts.yml
- group: other
  href: https://artifacts.apis.io/halliburton/vendors/halliburton-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halliburton-vendors.yml
- group: auth
  href: https://artifacts.apis.io/halliburton/security/halliburton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halliburton-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Halliburton-Landmark
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/halliburton
- group: company
  title: ''
  type: Website
  url: https://www.halliburton.com
- group: other
  title: ''
  type: Landmark
  url: https://www.landmark.solutions
- group: other
  title: ''
  type: OSDU
  url: https://osduforum.org
- group: operate
  title: ''
  type: Support
  url: https://www.halliburton.com/en/software/customer-support
- group: start
  title: ''
  type: Login
  url: https://login.ienergycloud.solutions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halliburton.com/en/about-us/corporate-governance/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.halliburton.com/en/about-us/corporate-governance/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/halliburton/terms/halliburton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halliburton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halliburton/privacy/halliburton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halliburton-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halliburton/eligibility/halliburton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halliburton-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/halliburton/data-license/halliburton-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halliburton-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Halliburton publishes no public API or developer docs; Landmark/DecisionSpace software documentation and support sit behind the css.lgc.com customer portal and the iEnergy cloud login, and developer/api hosts do not resolve.
  evidence:
  - status: 200
    url: https://www.halliburton.com/en/software/customer-support
  - status: 404
    url: https://www.halliburton.com/llms.txt
  - status: 200
    url: https://www.halliburton.com/en/software/osdu.html
  reason: customer-only-docs
  state: gated
created: '2026-03-21'
description: Halliburton delivers advanced products and services to meet the evolving needs of the global energy industry, driving innovation, reliability, and performance. Halliburton operates enterprise software platforms such as DecisionSpace 365, Landmark, and iEnergy, but does not currently publish a public, openly accessible REST API for general developer use. Its Landmark software (now served from halliburton.com/en/software) supports the OSDU Data Platform, and customer support runs through a Landmark customer portal and iEnergy cloud login.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/halliburton.png
layout: provider
modified: '2026-10-20'
name: Halliburton
nav: Providers
network: true
overview: 'Halliburton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fortune 500, Oil and Gas, Oilfield Services, and Software.


  Halliburton''s developer surface includes support and 16 more developer resources.'
press:
- date: ''
  title: Press Releases - Halliburton
  url: https://halliburton.gcs-web.com/news-and-events/press-releases?_correlationId=1896&page=9
- date: ''
  title: News and Press Releases
  url: https://www.halliburton.com/en/about-us/press-release
- date: ''
  title: Press Releases
  url: https://ir.halliburton.com/news-and-events/press-releases
- date: ''
  title: World's first AI-enabled technology successfully ...
  url: https://www.halliburton.com/en/about-us/press-release/world-first-ai-enabled-technology-successfully-implemented-by-aiq-and-halliburton-in-adnoc-upstream-operations
- date: ''
  title: Accelerating Digital Supply Chain Transformation
  url: https://www.halliburton.com/en/about-us/press-release/halliburton-accenture-digital-supply-chain-transformation
random_paper: 28
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halliburton/halliburton-2026-06-20T182503.png
security:
- kind: domain-security
  name: Halliburton Domain Security
  slug: halliburton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: halliburton
tags:
- Energy
- Fortune 500
- Oil and Gas
- Oilfield Services
- Software
- Data Platforms
- OSDU
website: https://www.halliburton.com
---
