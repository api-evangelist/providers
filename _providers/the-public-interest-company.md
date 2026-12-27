---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: design
  href: https://artifacts.apis.io/the-public-interest-company/conformance/the-public-interest-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-public-interest-company-conformance.yml
- group: other
  href: https://artifacts.apis.io/the-public-interest-company/hosts/the-public-interest-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-public-interest-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-public-interest-company/vendors/the-public-interest-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-public-interest-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-public-interest-company/security/the-public-interest-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-public-interest-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.publicinterest.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.publicinterest.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.publicinterest.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.publicinterest.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.publicinterest.com/resources
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/publicinterestco
coverage:
  checked: '2026-12-24'
  detail: publicinterest.com is a Squarespace marketing site for a healthcare claims-recovery service; its nav, sitemap and legal pages name no API, developer docs or integration surface (the terms mention only a secure portal for sharing PHI with clients), and no OpenAPI, llms.txt or well-known document is served.
  evidence:
  - status: 200
    url: https://www.publicinterest.com/
  - status: 200
    url: https://www.publicinterest.com/sitemap.xml
  - status: 404
    url: https://www.publicinterest.com/llms.txt
  - status: 404
    url: https://www.publicinterest.com/.well-known/security.txt
  - status: 200
    url: https://www.publicinterest.com/terms-of-use
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: The Public Interest Company, LLC is a Boca Raton, Florida healthcare recovery firm that works with health plans, risk-bearing provider groups, self-funded employers and public sector organizations to identify and recover claims that should have been paid by third-party insurers, pairing predictive data science and AI/ML claim analysis with in-house legal enforcement on a contingency (all-upside) model. It is HITRUST i1 certified and backed by SignalFire. It publishes no public API or developer program.
image: http://static1.squarespace.com/static/67182964bc57847c264d7971/t/671e4f9f710df8307410328a/1730039712055/TPIC_LOGO_RGB_NAVY.png?format=1500w
layout: provider
modified: '2026-12-24'
name: The Public Interest Company
nav: Providers
network: true
overview: 'The Public Interest Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Claims Recovery, and Subrogation.


  The Public Interest Company''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: The Public Interest Company Plans Pricing
  plan_count: 0
  slug: the-public-interest-company-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 11.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Public Interest Company Domain Security
  slug: the-public-interest-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-public-interest-company
tags:
- Company
- Healthcare
- Health Insurance
- Claims Recovery
- Subrogation
- Artificial Intelligence
- Legal
website: https://www.publicinterest.com/
---
