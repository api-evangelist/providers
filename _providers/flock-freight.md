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
  href: https://artifacts.apis.io/flock-freight/security/flock-freight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flock-freight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flock-freight/security/flock-freight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flock-freight-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.flockfreight.com/resources/security
- group: company
  title: ''
  type: Website
  url: https://www.flockfreight.com
- group: build
  title: ''
  type: Integrations
  url: https://www.flockfreight.com/freight-shipping/shipper-platform/integrations/overview
- group: operate
  title: ''
  type: Support
  url: https://www.flockfreight.com/customer-help
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.flockfreight.com/carrier-help
- group: company
  title: ''
  type: Blog
  url: https://www.flockfreight.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flockfreight
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flockfreight.com/resources/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flockfreight.com/resources/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.flockfreight.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/flock-freight/terms/flock-freight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flock-freight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flock-freight/privacy/flock-freight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flock-freight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flock-freight/eligibility/flock-freight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flock-freight-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flock-freight/data-license/flock-freight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flock-freight-data-license.yml
created: '2026-07-17'
description: Flock Freight is a freight technology company and licensed freight brokerage that pioneered shared truckload (STL) shipping through its FlockDirect service. Its AI-powered pooling technology algorithmically combines multiple partial shipments from different businesses into a single multi-stop full truckload, giving shippers truckload-level service, damage rates, and speed without paying for a full trailer, while cutting empty miles and carbon emissions. The platform provides automated spot rating via API, TMS integrations, and EDI connectivity (204/210/211/214/990/997) for shippers and carriers. Backed by GV and the SoftBank Vision Fund, the company is a certified B Corporation.
image: https://cdn.prod.website-files.com/656b56e5fc9ae6eba29a2fcf/657387f60e5d5f605e8375cb_Favicon-256.png
layout: provider
modified: '2026-07-19'
name: Flock Freight
nav: Providers
network: true
overview: 'Flock Freight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Freight, Logistics, and Shipping.


  Flock Freight''s developer surface includes support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flock-freight/flock-freight-2026-07-25T214810.png
security:
- kind: domain-security
  name: Flock Freight Domain Security
  slug: flock-freight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flock Freight Vulnerability Disclosure
  slug: flock-freight-vulnerability-disclosure
  summary_line: no policy recorded
slug: flock-freight
tags:
- Company
- Enterprise
- Freight
- Logistics
- Shipping
- Transportation
- Supply Chain
- Freight Brokerage
website: https://www.flockfreight.com
---
