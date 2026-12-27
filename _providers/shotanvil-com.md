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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/shotanvil-com/llms/shotanvil-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotanvil-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shotanvil-com/hosts/shotanvil-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shotanvil-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shotanvil-com/vendors/shotanvil-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shotanvil-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shotanvil.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shotanvil.com/privacy
- group: auth
  href: https://artifacts.apis.io/shotanvil-com/security/shotanvil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotanvil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotanvil.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shotanvil.com/#playground
- group: start
  title: ''
  type: GettingStarted
  url: https://shotanvil.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://shotanvil.com/blog
- group: commercial
  href: https://artifacts.apis.io/shotanvil-com/terms/shotanvil-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shotanvil-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shotanvil-com/privacy/shotanvil-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shotanvil-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shotanvil-com/eligibility/shotanvil-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shotanvil-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shotanvil-com/ai-preferences/shotanvil-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shotanvil-com-ai-preferences.yml
coverage:
  checked: '2026-10-31'
  detail: Provider's documentation site is a JavaScript-rendered single-page app with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://shotanvil.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: ShotAnvil is a technology company specializing in providing robust API management and integration solutions for enterprises. Founded to simplify complex API ecosystems, ShotAnvil offers a suite of tools including API gateways, developer portals, analytics, and security features. Their platform enables businesses to design, secure, monitor, and monetize APIs efficiently, fostering faster development cycles and better partner integrations. With a focus on scalability and compliance, ShotAnvil serves clients across finance, healthcare, and SaaS sectors, delivering reliable performance and comprehensive support.
image: https://shotanvil.com/opengraph-image.png
layout: provider
modified: '2026-10-31'
name: shotanvil-com
nav: Providers
network: true
overview: 'shotanvil-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Management, Integration, Enterprise, Security, and Scalability.


  shotanvil-com''s developer surface includes getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shotanvil-com/shotanvil-com-2026-11-03T143142.png
security:
- kind: domain-security
  name: shotanvil-com Domain Security
  slug: shotanvil-com-domain-security
  summary_line: TLSv1.3
slug: shotanvil-com
tags:
- API Management
- Integration
- Enterprise
- Security
- Scalability
website: https://shotanvil.com/
---
