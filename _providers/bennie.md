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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bennie.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bennie.com/blog/rss.xml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bennie.com/
- group: agent
  href: https://artifacts.apis.io/bennie/well-known/bennie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bennie-well-known.yml
- group: other
  href: https://artifacts.apis.io/bennie/hosts/bennie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bennie-hosts.yml
- group: other
  href: https://artifacts.apis.io/bennie/vendors/bennie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bennie-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bennie.com/security
- group: other
  title: ''
  type: Leadership
  url: https://www.bennie.com/leadership
- group: auth
  href: https://artifacts.apis.io/bennie/security/bennie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bennie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bennie/security/bennie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bennie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bennie.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://login.bennie.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bennie.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.bennie.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://bennie-6093715.hs-sites.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bennie.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bennie.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bennie/terms/bennie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bennie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bennie/privacy/bennie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bennie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bennie/eligibility/bennie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bennie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bennie/ai-preferences/bennie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bennie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bennie/data-license/bennie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bennie-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: API spec URLs on portal.bennie.com return HTML pages rendered by JavaScript, not machine‑readable OpenAPI documents.
  evidence:
  - status: 200
    url: https://portal.bennie.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Bennie provides modern, cost-effective employee benefits through a top‑rated app and brokerage platform. It offers consulting, health plans, business insurance, and a seamless digital experience for employers and employees. Bennie partners with leading providers to deliver self‑funded health plans, P&C coverage, and HR technology solutions, aiming to reimagine the employee experience.
image: https://www.bennie.com/hubfs/assets/images/logos/featured-image@2x.jpg
layout: provider
modified: '2026-10-06'
name: Bennie
nav: Providers
network: true
overview: 'Bennie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits, Human Resources, Software-as-a-Service, and Insurance.


  Bennie''s developer surface includes engineering blog, getting-started guide, support, and 19 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 21.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bennie/bennie-2026-10-11T101906.png
security:
- kind: domain-security
  name: Bennie Domain Security
  slug: bennie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bennie Trust Center
  slug: bennie-trust-center
  summary_line: SOC 2, HIPAA
slug: bennie
tags:
- Company
- Benefits
- Human Resources
- Software-as-a-Service
- Insurance
- Employee Benefits
website: https://www.bennie.com
---
