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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No public developer API is provided; the site is an e‑commerce storefront built on Shopify.
  name: Brother's Bond Bourbon API
  slug: brother-s-bond-bourbon-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/brother-s-bond-bourbon/llms/brother-s-bond-bourbon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brother-s-bond-bourbon-llms.txt
- group: agent
  href: https://artifacts.apis.io/brother-s-bond-bourbon/well-known/brother-s-bond-bourbon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brother-s-bond-bourbon-well-known.yml
- group: other
  href: https://artifacts.apis.io/brother-s-bond-bourbon/hosts/brother-s-bond-bourbon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brother-s-bond-bourbon-hosts.yml
- group: other
  href: https://artifacts.apis.io/brother-s-bond-bourbon/vendors/brother-s-bond-bourbon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brother-s-bond-bourbon-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://brothersbondbourbon.com/pages/press
- group: auth
  href: https://artifacts.apis.io/brother-s-bond-bourbon/security/brother-s-bond-bourbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brother-s-bond-bourbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brothersbondbourbon.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brothersbondbourbon.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brothersbondbourbon.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://brothersbondbourbon.com/account
- group: operate
  title: ''
  type: Support
  url: https://brothersbondbourbon.com/pages/find-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://store.brothersbondbourbon.com
- group: commercial
  href: https://artifacts.apis.io/brother-s-bond-bourbon/terms/brother-s-bond-bourbon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brother-s-bond-bourbon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brother-s-bond-bourbon/privacy/brother-s-bond-bourbon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brother-s-bond-bourbon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brother-s-bond-bourbon/eligibility/brother-s-bond-bourbon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brother-s-bond-bourbon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brother-s-bond-bourbon/ai-preferences/brother-s-bond-bourbon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brother-s-bond-bourbon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brother-s-bond-bourbon/data-license/brother-s-bond-bourbon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brother-s-bond-bourbon-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: Main site renders via JavaScript and the API is a Shopify storefront with no public developer docs.
  evidence:
  - status: 200
    url: https://brothersbondbourbon.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Brother's Bond Bourbon is a craft bourbon brand founded by actors Ian Somerhalder and Paul Wesley. The company produces award‑winning straight bourbon, blended rye, and limited‑edition releases, emphasizing sustainability and innovative grain blends. Their website showcases the story, method, product lineup, and press coverage, positioning the brand within the premium spirits market.
image: http://brothersbondbourbon.com/cdn/shop/files/bbb-website-social-share-01.jpg?v=1727736451&width=2048
layout: provider
modified: '2026-10-06'
name: Brother's Bond Bourbon
nav: Providers
network: true
overview: 'Brother''s Bond Bourbon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spirits, Craft Bourbon, Sustainability, and Premium.


  Brother''s Bond Bourbon''s developer surface includes signup flow, support, and 15 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brother-s-bond-bourbon/brother-s-bond-bourbon-2026-11-03T122701.png
security:
- kind: domain-security
  name: Brother's Bond Bourbon Domain Security
  slug: brother-s-bond-bourbon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brother-s-bond-bourbon
tags:
- Company
- Spirits
- Craft Bourbon
- Sustainability
- Premium
website: https://brothersbondbourbon.com
---
