---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner/reseller REST API to embed Lovys insurance products — real-time quotes, plans/pricing/coverage, customer data, policy purchase and activation, and policy lifecycle/renewals across home, smartp
  name: Lovys Partner API
  slug: lovys-partner-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://lovys.com/fr/blog
- group: company
  title: ''
  type: Website
  url: https://lovys.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lovys.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lovys.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lovys.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lovys.com/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lovys.com/api-changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.lovys.com/support
- group: start
  title: ''
  type: SignUp
  url: https://docs.lovys.com/signup
- group: start
  title: ''
  type: Login
  url: https://docs.lovys.com/signin
- group: auth
  href: https://artifacts.apis.io/lovys/authentication/lovys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lovys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lovys/security/lovys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovys-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lovys/llms/lovys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovys-llms.txt
created: '2026-07-17'
description: 'Lovys is a European digital neo-insurance provider offering flexible, subscription-based cover for home (habitation), smartphone, and pet insurance, designed to be managed entirely online and adjusted month to month. Beyond its direct-to-consumer product, Lovys operates a Partner API (the "Lovys Partner API") that lets resellers and platforms embed insurance into their own experiences: creating and managing real-time quotes, retrieving plans, pricing and coverage options, capturing and managing customer data, enabling policy purchase and activation, and handling the policy lifecycle, updates, and renewals. The Partner API is fronted by Azure API Management and authenticated with OAuth2 via Microsoft Entra ID / Azure Active Directory B2C. The public developer portal (docs.lovys.com) documents getting-started, onboarding, quoting, purchase, and end-to-end partner guides alongside an API reference covering account, customer, quote, basket, orders, payments, policies, and reference-data
  resources.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lovys.png
layout: provider
modified: '2026-10-06'
name: Lovys
nav: Providers
network: true
overview: 'Lovys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Embedded Insurance, and Partner API.


  Lovys'' developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, support, signup flow, and 6 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    base: 16.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovys/lovys-2026-07-25T225619.png
security:
- kind: authentication
  name: Lovys Authentication
  slug: lovys-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lovys Domain Security
  slug: lovys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lovys
tags:
- Company
- Insurance
- Insurtech
- Embedded Insurance
- Partner API
- Home Insurance
- Pet Insurance
- Smartphone Insurance
- OAuth
- Azure API Management
- Authentication
website: https://lovys.com/
---
