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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/textmarketer/plans/textmarketer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textmarketer-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/textmarketer/llms/textmarketer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textmarketer-llms.txt
- group: other
  href: https://artifacts.apis.io/textmarketer/hosts/textmarketer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textmarketer-hosts.yml
- group: other
  href: https://artifacts.apis.io/textmarketer/vendors/textmarketer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/textmarketer-vendors.yml
- group: build
  href: https://artifacts.apis.io/textmarketer/packages/textmarketer-packages.yml
  title: ''
  type: SDKs
  url: packages/textmarketer-packages.yml
- group: build
  href: https://artifacts.apis.io/textmarketer/packages/textmarketer-packages.yml
  title: ''
  type: Packages
  url: packages/textmarketer-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.textmarketer.co.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TextMarketer
- group: auth
  href: https://artifacts.apis.io/textmarketer/security/textmarketer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textmarketer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textmarketer.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.textmarketer.co.uk/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.textmarketer.co.uk/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.textmarketer.co.uk/sms-gateway-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.textmarketer.co.uk/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://www.textmarketer.co.uk/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.textmarketer.co.uk/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.textmarketer.co.uk/bulk-sms-prices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textmarketer.co.uk/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textmarketer.co.uk/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.textmarketer.co.uk/sign-up/
- group: start
  title: ''
  type: SignUp
  url: https://www.textmarketer.co.uk/signup/
- group: commercial
  href: https://artifacts.apis.io/textmarketer/terms/textmarketer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/textmarketer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/textmarketer/privacy/textmarketer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/textmarketer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/textmarketer/eligibility/textmarketer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/textmarketer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/textmarketer/data-license/textmarketer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/textmarketer-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The developer portal provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.textmarketer.co.uk/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Text Marketer provides business SMS marketing services in the UK, offering bulk SMS, web SMS, SMS surveys, incoming SMS, short codes, email‑to‑SMS, and API integration for businesses to engage customers via text messaging. Their platform includes a developer portal, pricing plans, and resources such as guides and webinars to help users implement SMS solutions efficiently.
image: https://www.textmarketer.co.uk/wp-content/uploads/Hero-Image-01.svg
layout: provider
modified: '2026-10-27'
name: Text Marketer
nav: Providers
network: true
overview: 'Text Marketer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, United Kingdom, Business, and Communications.


  Text Marketer''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Text Marketer Plans Pricing
  plan_count: 3
  slug: textmarketer-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 20.4
      score: 7.3
      weight: 0.15
    base: 33.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textmarketer/textmarketer-2026-11-03T144515.png
security:
- kind: domain-security
  name: Text Marketer Domain Security
  slug: textmarketer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: textmarketer
tags:
- SMS
- Marketing
- United Kingdom
- Business
- Communications
website: https://www.textmarketer.co.uk/
---
