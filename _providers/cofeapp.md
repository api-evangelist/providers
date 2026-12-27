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
api_count: 1
apis:
- description: API for the COFE platform offering agentic commerce and procurement capabilities.
  name: COFE Platform API
  slug: cofe-platform-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/cofeapp/conformance/cofeapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cofeapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cofeapp/llms/cofeapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofeapp-llms.txt
- group: other
  href: https://artifacts.apis.io/cofeapp/hosts/cofeapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cofeapp-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.cofeapp.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://www.cofeapp.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/cofeapp/security/cofeapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofeapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cofeapp.com
- group: company
  title: ''
  type: About
  url: https://www.cofeapp.com/company/about
- group: company
  title: ''
  type: News
  url: https://www.cofeapp.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofeapp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cofeapp.com/terms-and-conditions-users
- group: auth
  href: https://artifacts.apis.io/cofeapp/security/cofeapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofeapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cofeapp.com
- group: company
  title: ''
  type: About
  url: https://www.cofeapp.com/company/about
- group: company
  title: ''
  type: News
  url: https://www.cofeapp.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofeapp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cofeapp.com/terms-and-conditions-users
- group: commercial
  href: https://artifacts.apis.io/cofeapp/terms/cofeapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cofeapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cofeapp/privacy/cofeapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cofeapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cofeapp/eligibility/cofeapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cofeapp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cofeapp/data-license/cofeapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cofeapp-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cofeapp.com
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Cofeapp, operating under the brand COFE Technologies, provides an agentic platform combining Agentic Commerce and Agentic Procurement engines. The platform powers a super‑app used by millions, offering e‑commerce, ordering, payments, loyalty, data intelligence, and enterprise automation solutions across the MENA region. It serves both consumer and enterprise customers, enabling businesses to run their operations with AI‑driven agents and a unified data model.
image: https://www.cofeapp.com/og.jpg
layout: provider
modified: '2026-10-09'
name: Cofeapp
nav: Providers
network: true
overview: 'Cofeapp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform, Artificial Intelligence, Commerce, and Procurement.


  Cofeapp''s developer surface includes engineering blog, product news, and 19 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cofeapp/cofeapp-2026-11-03T124743.png
security:
- kind: domain-security
  name: Cofeapp Domain Security
  slug: cofeapp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cofeapp
tags:
- Company
- Platform
- Artificial Intelligence
- Commerce
- Procurement
- MENA
website: https://www.cofeapp.com
---
