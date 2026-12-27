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
- group: other
  href: https://artifacts.apis.io/sigma-healthcare/hosts/sigma-healthcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigma-healthcare-hosts.yml
- group: build
  href: https://artifacts.apis.io/sigma-healthcare/integrations/sigma-healthcare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sigma-healthcare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sigma-healthcare/vendors/sigma-healthcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigma-healthcare-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://sigmahealthcare.com.au/register-my-organisation/
- group: auth
  href: https://artifacts.apis.io/sigma-healthcare/security/sigma-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigma-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigmahealthcare.com.au/
- group: company
  title: ''
  type: AboutUs
  url: https://sigmahealthcare.com.au/about-us/
- group: company
  title: ''
  type: Newsroom
  url: https://sigmahealthcare.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://sigmahealthcare.com.au/contact-us/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investorcentre.sigmahealthcare.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigmahealthcare.com.au/website-terms-and-conditions
- group: commercial
  title: ''
  type: SupplierTerms
  url: https://sigmahealthcare.com.au/wholesale/suppliers/terms-and-resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigmahealthcare.com.au/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/sigma-healthcare/terms/sigma-healthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sigma-healthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sigma-healthcare/privacy/sigma-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sigma-healthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sigma-healthcare/eligibility/sigma-healthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sigma-healthcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sigma-healthcare/ai-preferences/sigma-healthcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sigma-healthcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sigma-healthcare/data-license/sigma-healthcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sigma-healthcare-data-license.yml
created: '2026-10-22'
description: 'Sigma Healthcare is an Australian healthcare company that describes itself as a leading network of independent and franchised pharmacies across Australia, with a heritage spanning over 110 years. Its site presents its pharmacy brands (including Chemist Warehouse), a wholesale business with a pharmaceutical distribution network, 3PL/4PL logistics services, supplier programs and community pharmacy accounts, plus an investor centre and the Sigma Connect ordering portal. Added from the API Evangelist harvest backlog (source: australia-apidays-2026); no public developer API is advertised on its website.'
image: https://sigmahealthcare.com.au/wp-content/themes/sigma/resources/images/logos/sigma-healthcare.png
layout: provider
modified: '2026-10-22'
name: Sigma Healthcare
nav: Providers
network: true
overview: 'Sigma Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Pharmaceutical Distribution, and Wholesale.


  Sigma Healthcare''s developer surface includes signup flow, support, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigma-healthcare/sigma-healthcare-2026-11-03T143154.png
security:
- kind: domain-security
  name: Sigma Healthcare Domain Security
  slug: sigma-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sigma-healthcare
tags:
- Company
- Healthcare
- Pharmacy
- Pharmaceutical Distribution
- Wholesale
- Logistics
- Retail
- Australia
website: https://sigmahealthcare.com.au/
---
