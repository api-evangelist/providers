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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BabyList does not publish a public developer API; the site provides consumer features only.
  name: BabyList API
  slug: babylist-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/babylist/hosts/babylist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/babylist-hosts.yml
- group: build
  href: https://artifacts.apis.io/babylist/integrations/babylist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/babylist-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/babylist/vendors/babylist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/babylist-vendors.yml
- group: build
  href: https://artifacts.apis.io/babylist/packages/babylist-packages.yml
  title: ''
  type: SDKs
  url: packages/babylist-packages.yml
- group: build
  href: https://artifacts.apis.io/babylist/packages/babylist-packages.yml
  title: ''
  type: Packages
  url: packages/babylist-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.babylist.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.babylist.com/about/press
- group: other
  title: ''
  type: Leadership
  url: https://www.babylist.com/about/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://help.babylist.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/babylist
- group: company
  title: ''
  type: Website
  url: https://babylist.com
- group: company
  title: ''
  type: Blog
  url: https://www.babylist.com/hello-baby
- group: start
  title: ''
  type: SignUp
  url: https://www.babylist.com/registry/new
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.babylist.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.babylist.com/terms
- group: agent
  href: https://artifacts.apis.io/babylist/llms/babylist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/babylist-llms.txt
- group: agent
  href: https://artifacts.apis.io/babylist/well-known/babylist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/babylist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/babylist/security/babylist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babylist-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/babylist/terms/babylist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/babylist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/babylist/privacy/babylist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babylist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/babylist/eligibility/babylist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/babylist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/babylist/ai-preferences/babylist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/babylist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/babylist/data-license/babylist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/babylist-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: API documentation requires authentication, as the MCP endpoint returned 401.
  evidence:
  - status: 401
    url: https://help.babylist.com/mcp
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Babylist is the leading universal baby registry and a baby-focused commerce and content company for growing families. Because the registry is universal, parents can add any product from any store — including Amazon, Target, and Etsy — to a single list. Babylist has grown into a full ecosystem spanning the Babylist registry, the Babylist Shop, Babylist Health (insurance-covered breast pumps), Babylist Money (family financial planning), expert product guides, and a flagship Los Angeles showroom. More than 10 million people shop with Babylist every year. Surfaced as a portfolio company of 500-global and norwest-venture-partners and added to the API Evangelist network; Babylist runs no public developer API, but it does publish an llms.txt agent surface and an OpenID Connect discovery document.
image: https://www.babylist.com/apple-touch-icon-180x180.png
layout: provider
modified: '2026-07-18'
name: BabyList
nav: Providers
network: true
overview: 'BabyList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Registry, E-Commerce, Retail, and Family.


  BabyList''s developer surface includes support, documentation, engineering blog, signup flow, and 19 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/babylist/babylist-2026-07-25T202157.png
security:
- kind: domain-security
  name: BabyList Domain Security
  slug: babylist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: babylist
tags:
- Company
- Baby Registry
- E-Commerce
- Retail
- Family
- Parenting
- Health
- Shopping
website: https://babylist.com
---
