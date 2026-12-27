---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/yazio/security/yazio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yazio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yazio/authentication/yazio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yazio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yazio/security/yazio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yazio-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/yazio/hosts/yazio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yazio-hosts.yml
- group: build
  href: https://artifacts.apis.io/yazio/integrations/yazio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/yazio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yazio/vendors/yazio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yazio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.yazio.com/en/press
- group: company
  title: ''
  type: Blog
  url: https://www.yazio.com/en/press
- group: company
  title: ''
  type: Website
  url: https://www.yazio.com
- group: operate
  title: ''
  type: Support
  url: https://help.yazio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.yazio.com/hc/en-us/articles/203444951-Terms-of-Use-Privacy-Policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yazio.com/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.yazio.com/en/app/account/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yazio
- group: auth
  href: https://artifacts.apis.io/yazio/security/yazio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yazio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/yazio/terms/yazio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yazio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yazio/privacy/yazio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yazio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yazio/eligibility/yazio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yazio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yazio/ai-preferences/yazio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yazio-ai-preferences.yml
coverage:
  checked: '2026-10-20'
  detail: YAZIO's only API is the undocumented private backend at yzapi.yazio.com that its own apps call — it answers 401 with an empty body to anonymous requests, issues OAuth client credentials through no public process, is linked from nowhere on yazio.com, and every OpenAPI, SDK and MCP server for it is third-party reverse-engineering whose own README states YAZIO does not publish, endorse or support it.
  evidence:
  - status: 404
    url: https://yzapi.yazio.com/
  - status: 404
    url: https://www.yazio.com/en/developers
  - status: 404
    url: https://www.yazio.com/openapi.json
  - status: 404
    url: https://yzapi.yazio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: 'YAZIO GmbH is an Erfurt, Germany based digital health company whose nutrition app pairs calorie and macro tracking with barcode scanning, AI photo food logging, an intermittent-fasting timer, a 3,000-recipe library and body-metric tracking across iOS, Android and the web. The company describes itself as remote-first, cites more than 100 million downloads across over 150 countries, and sells a freemium product: a free tier plus a "YAZIO PRO" subscription transacted through the Apple App Store and Google Play rather than through a pricing page on yazio.com. YAZIO publishes no developer program of any kind — no developer portal, no API reference, no OpenAPI, AsyncAPI or GraphQL contract, no SDKs, no CLI, no MCP server, no changelog, no status page and no security.txt. Its apps talk to a private backend at https://yzapi.yazio.com, which is live but answers 401 with an empty body to anonymous requests and issues OAuth client credentials through no public process. Every YAZIO OpenAPI
  description, client library and MCP server in circulation is third-party reverse-engineering that states in its own README that it is unofficial and unaffiliated.'
image: https://images.yazio-cdn.com/process/plain/frontend/web/general/yazio-og-image.png
layout: provider
modified: '2026-10-06'
name: YAZIO
nav: Providers
network: true
overview: 'YAZIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Nutrition, and Calorie Tracking.


  YAZIO''s developer surface includes authentication, engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: YAZIO Plans Pricing
  plan_count: 0
  slug: yazio-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: YAZIO Rate Limits
  slug: yazio-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 12.1
      score: 21.6
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yazio/yazio-2026-09-02T171238.png
security:
- kind: authentication
  name: YAZIO Authentication
  slug: yazio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: YAZIO Domain Security
  slug: yazio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: YAZIO Vulnerability Disclosure
  slug: yazio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yazio
tags:
- Company
- Health
- Digital Health
- Nutrition
- Calorie Tracking
- Weight Management
- Intermittent Fasting
- Fitness
- Consumer Health
- Mobile App
- Germany
website: https://www.yazio.com
---
