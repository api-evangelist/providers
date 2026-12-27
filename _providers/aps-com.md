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
  href: https://artifacts.apis.io/aps-com/hosts/aps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aps-com/vendors/aps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aps-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aps.com/en/Utility/Regulatory-and-Legal/Terms-of-Use
- group: operate
  title: ''
  type: Support
  url: https://www.aps.com/en/Utility/Help
- group: auth
  href: https://artifacts.apis.io/aps-com/security/aps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aps.com
- group: start
  title: ''
  type: Login
  url: https://www.aps.com/en/Authorization/Login
- group: company
  title: ''
  type: Newsroom
  url: https://www.aps.com/en/About/Our-Company/Newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aps.com/en/Utility/Regulatory-and-Legal/Privacy-Policy
- group: commercial
  href: https://artifacts.apis.io/aps-com/terms/aps-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aps-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aps-com/privacy/aps-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aps-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aps-com/eligibility/aps-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aps-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aps-com/ai-preferences/aps-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aps-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aps-com/data-license/aps-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aps-com-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: APS publishes no developer portal, API documentation or machine-readable contract. api.aps.com and developer.aps.com do not resolve; contract discovery across www, build, careers and marketplace found no OpenAPI, AsyncAPI or GraphQL (marketplace.aps.com/mcp answers 403 to every path, opaque). No Green Button Connect My Data program page exists in the sitemap (/Residential/Account/Green-Button 404s); customer data access is limited to logged-in usage downloads (Billing-and-Payment/Download-Usage) and EDI bill-file downloads (/en/EDI/EDI-Download-Bill-Files) for business accounts.
  evidence:
  - status: unresolved
    url: https://api.aps.com/
  - status: unresolved
    url: https://developer.aps.com/
  - status: 404
    url: https://www.aps.com/Residential/Account/Green-Button
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Arizona Public Service (APS) is Arizona's largest electric utility, a subsidiary of Pinnacle West Capital, serving residential and business customers across the state.
image: https://www.aps.com/-/media/APS/APSCOM-Images/About/Sustainability-and-Innovation/APSEmployeesLookingIntoDistanceSolarPanels033x.jpg?sc_lang=en
layout: provider
modified: '2026-10-13'
name: Arizona Public Service
nav: Providers
network: true
overview: 'Arizona Public Service is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, and Electricity.


  Arizona Public Service''s developer surface includes support and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aps-com/aps-com-2026-11-03T121043.png
security:
- kind: domain-security
  name: Arizona Public Service Domain Security
  slug: aps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aps-com
tags:
- Company
- Energy
- Utilities
- Electricity
website: https://www.aps.com
---
