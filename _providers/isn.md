---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The ISNetworld API is a RESTful, bearer-token authenticated HTTP API that lets ISN subscribers download their own ISNetworld data — company profile scorecards, connected contractor lists and related c
  name: ISNetworld API
  slug: isnetworld-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/isn/security/isn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/isn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/isn/security/isn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/isn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isn/security/isn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isn-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/isn/lifecycle/isn-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/isn-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/isn/hosts/isn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isn-hosts.yml
- group: other
  href: https://artifacts.apis.io/isn/vendors/isn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isn-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.isnetworld.com/en/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://help.isnetworld.com/
- group: operate
  href: https://artifacts.apis.io/isn/rate-limits/isn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isn-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/isn/security/isn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.isnetworld.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.isnetworld.com/en/faqs
- group: operate
  title: ''
  type: Support
  url: https://www.isnetworld.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://www.isnetworld.com/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.isnetworld.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://www.isnetworld.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.isnetworld.com/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.isnetworld.com/en/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.isnetworld.com/en/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.isnetworld.com/en/trust-center
- group: design
  href: https://artifacts.apis.io/isn/conformance/isn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isn-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/isn/plans/isn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/isn-plans-pricing.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.isnetworld.com/s/
- group: other
  href: https://artifacts.apis.io/isn/privacy/isn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/isn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/isn/compliance/isn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/isn-compliance.yml
coverage:
  checked: '2026-10-20'
  detail: ISN runs a live production REST API at api.isnetworld.com — GET /token, /validate-token, /1.0/VendorConnections/ConnectedContractors and /1.0/CompanyProfile/Scorecard/{isnId} all answer HTTP 401 against a 404 control — but its only reference surface is the API's own /help endpoint, which is itself authentication-gated, plus a Developer Integration Guide PDF issued to subscribers; the word "API" does not appear anywhere on the public isnetworld.com site or in its 916-URL sitemap.
  evidence:
  - status: 401
    url: https://api.isnetworld.com/help
  - status: 401
    url: https://api.isnetworld.com/token
  - status: 404
    url: https://api.isnetworld.com/openapi.json
  - status: 200
    url: https://help.isnetworld.com/s/
  reason: customer-only-docs
  state: gated
created: '2026-08-23'
description: ISN Software Corporation, which trades as ISN, is a Dallas, Texas based contractor and supplier information management company founded in 2001. Its subscription platform ISNetworld collects, verifies and continuously monitors health and safety, quality, insurance, training, cybersecurity and sustainability data on contractors and suppliers, then connects that record to the hiring clients who engage them across energy, chemicals, manufacturing, mining, utilities, construction, food and beverage, and telecom. ISN operates in more than 85 countries from offices in Dallas, Midland, Calgary, Montreal, Toronto, Mexico City, London, Perth, Sydney, Auckland, Dubai and Paris, and also ships ISN Empower, a worker-facing mobile app and learning management tool. The company is employee owned; Blackstone took a significant minority stake in December 2020 at a valuation above USD 2 billion. ISN runs a production REST API at api.isnetworld.com that lets subscribers pull their own ISNetworld
  data into internal systems, but the API is documented only to customers and there is no public developer portal, OpenAPI description, or SDK.
image: https://www.isnetworld.com/themes/custom/isn/touch-icon-512.png
layout: provider
modified: '2026-10-20'
name: ISN
nav: Providers
network: true
overview: 'ISN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contractor Management, Supplier Management, Health Safety and Environment, and Risk Management.


  ISN''s developer surface includes documentation, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: ISN Plans Pricing
  plan_count: 0
  slug: isn-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: ISN Rate Limits
  slug: isn-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 16.6
      score: 32.5
      weight: 0.15
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 28.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isn/isn-2026-09-02T145928.png
security:
- kind: authentication
  name: ISN Authentication
  slug: isn-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ISN Domain Security
  slug: isn-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ISN Vulnerability Disclosure
  slug: isn-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: ISN Trust Center
  slug: isn-trust-center
  summary_line: ISO/IEC 27001:2022, ISO 9001:2015, SOC 2 (published as "SSAE-16 SOC2"), ICSS 2020:2025 Gold Certification
slug: isn
tags:
- Company
- Contractor Management
- Supplier Management
- Health Safety and Environment
- Risk Management
- Compliance
- Supply Chain
- Sustainability
- Workforce
- Insurance
- Training
- Enterprise Software
website: https://www.isnetworld.com/en
---
