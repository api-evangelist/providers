---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/canary-technologies/plans/canary-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canary-technologies-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.canarytechnologies.com/post/rss.xml
- group: auth
  href: https://artifacts.apis.io/canary-technologies/security/canary-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/canary-technologies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/canary-technologies/security/canary-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canary-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canarytechnologies.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.canarytechnologies.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.canarytechnologies.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.canarytechnologies.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.canarytechnologies.com/login/
- group: operate
  title: ''
  type: Support
  url: https://resources.canarytechnologies.com/contact-canary-support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canarytechnologies.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canarytechnologies.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canarytech
- group: auth
  title: ''
  type: Compliance
  url: https://security.canarytechnologies.com/
- group: commercial
  href: https://artifacts.apis.io/canary-technologies/terms/canary-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canary-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canary-technologies/privacy/canary-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canary-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canary-technologies/eligibility/canary-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canary-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/canary-technologies/data-license/canary-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canary-technologies-data-license.yml
created: '2026-07-17'
description: Canary Technologies is an AI-powered hospitality management platform trusted by more than 20,000 hotels across 90+ countries, including brands such as Marriott International, Four Seasons, Choice Hotels, Wyndham, and IHG. Founded in 2016 and headquartered in San Francisco, Canary provides digital guest management — contactless mobile check-in/checkout, tablet registration, upsells, guest messaging, digital tipping, and Canary AI — along with PCI-compliant secure transactions and fraud prevention. The company maintains its own integration tooling and a partner/enterprise API that connects to 80+ property-management, payment, and hospitality systems (Oracle Hospitality, Mews, Cloudbeds, Sabre, Adyen, Shift4, and others), launching 5-10 new integrations per quarter. Canary does not publish a public developer portal or OpenAPI; API access is granted to hotel partners and integration providers.
image: https://cdn.prod.website-files.com/5c6d1141d51c77692887d502/6a3ae5a5707413d3229e72ae_canary-home.webp
layout: provider
modified: '2026-10-06'
name: Canary Technologies
nav: Providers
network: true
overview: 'Canary Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Guest Management, and Payments.


  Canary Technologies'' developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Canary Technologies Plans Pricing
  plan_count: 3
  slug: canary-technologies-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 19.5
      score: 15.1
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canary-technologies/canary-technologies-2026-07-25T204331.png
security:
- kind: domain-security
  name: Canary Technologies Domain Security
  slug: canary-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Canary Technologies Trust Center
  slug: canary-technologies-trust-center
  summary_line: SOC 2, PCI DSS
slug: canary-technologies
tags:
- Company
- Hospitality
- Hotels
- Guest Management
- Payments
- Travel
- Integration
- Artificial Intelligence
website: https://www.canarytechnologies.com/
---
