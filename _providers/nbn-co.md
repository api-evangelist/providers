---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'B2B Access under the Wholesale Broadband Agreement Platform Interfacing Service: contracted retail service providers integrate their RSP B2B Applications with an API gateway hosted by nbn, using digit'
  name: nbn Platform Interfacing Service (B2B Access)
  slug: nbn-platform-interfacing-service-b2b-access
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nbn-co/plans/nbn-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nbn-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nbn-co/authentication/nbn-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nbn-co-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.nbnco.com.au/support/network-status
- group: design
  href: https://artifacts.apis.io/nbn-co/lifecycle/nbn-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nbn-co-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/nbn-co/hosts/nbn-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nbn-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/nbn-co/vendors/nbn-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nbn-co-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.nbnco.com.au/register
- group: auth
  href: https://artifacts.apis.io/nbn-co/security/nbn-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nbn-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nbnco.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.nbnco.com.au/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.nbnco.com.au/corporate-information/about-nbn-co/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.nbnco.com.au/support
- group: operate
  title: ''
  type: NetworkStatus
  url: https://www.nbnco.com.au/support/network-status
- group: commercial
  title: ''
  type: Plans
  url: https://www.nbnco.com.au/business/small-business/plans
- group: company
  title: ''
  type: Careers
  url: https://www.nbnco.com.au/corporate-information/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nbnco.com.au/utility/terms-and-conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nbnco.com.au/utility/privacy-policy
- group: commercial
  title: ''
  type: PlatformInterfacingServiceTerms
  url: https://www.nbnco.com.au/content/dam/nbn/documents/sell/wba/2024/sfaa-wba-nbn-platform-interfacing-service-service-terms-20241003.pdf.coredownload.pdf
- group: commercial
  href: https://artifacts.apis.io/nbn-co/terms/nbn-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nbn-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nbn-co/privacy/nbn-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nbn-co-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/nbn-co/ai-preferences/nbn-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nbn-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nbn-co/data-license/nbn-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nbn-co-data-license.yml
created: '2026-10-22'
description: 'NBN Co (styled "nbn") is the Australian Government-owned wholesale operator of the National Broadband Network, building and running the fixed-line, fixed wireless and satellite access network that retail service providers (RSPs) resell to homes and businesses across Australia. Its website describes the mission as "evolving Australia''s digital backbone to meet the ever-changing needs of people across the country." NBN Co does not publish a public developer API; its Wholesale Broadband Agreement Platform Interfacing Service terms describe B2B Access for contracted RSPs through an API gateway hosted by nbn and an nbn Developer Portal, both gated to wholesale customers. Surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://www.nbnco.com.au/content/config/website-footer/_jcr_content/root/container/website_footer_new/imageLogo.coreimg.png/1687751244726/nbn-logo.png
layout: provider
modified: '2026-10-22'
name: NBN Co
nav: Providers
network: true
overview: 'NBN Co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Broadband, Wholesale, and Australia.


  NBN Co''s developer surface includes authentication, signup flow, engineering blog, support, and 18 more developer resources.'
plans:
- name: NBN Co Plans Pricing
  plan_count: 5
  slug: nbn-co-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: NBN Co Rate Limits
  slug: nbn-co-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.67
      facet: regulatory
      mean: 20.4
      score: 15.9
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 14.3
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
  previous_composite: 24.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nbn-co/nbn-co-2026-11-03T140040.png
security:
- kind: authentication
  name: NBN Co Authentication
  slug: nbn-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NBN Co Domain Security
  slug: nbn-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nbn-co
tags:
- Company
- Telecommunications
- Broadband
- Wholesale
- Australia
- Network Infrastructure
- B2B
website: https://www.nbnco.com.au/
---
