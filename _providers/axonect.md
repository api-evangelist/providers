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
- group: other
  href: https://artifacts.apis.io/axonect/hosts/axonect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axonect-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axonect.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axonect.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://axonect.com/news
- group: company
  title: ''
  type: Blog
  url: https://axonect.com/blog/
- group: auth
  href: https://artifacts.apis.io/axonect/security/axonect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axonect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axonect.com/
- group: commercial
  href: https://artifacts.apis.io/axonect/terms/axonect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axonect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axonect/privacy/axonect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axonect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axonect/eligibility/axonect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axonect-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/axonect/data-license/axonect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axonect-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://axonect.com/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: Axiata Digital Labs, operating under the brand Axonect, provides a comprehensive API platform enabling telco and digital services. The platform offers over 2000 microservices covering payments, messaging, identity, and more, aimed at developers and enterprises to build, monetize, and manage digital experiences. It emphasizes AI, data analytics, and robust governance to accelerate product delivery and reduce IT costs.
image: https://axonect.com/wp-content/uploads/2024/10/axonect_logo_b.png
layout: provider
modified: '2026-10-20'
name: Axiata Digital Labs
nav: Providers
network: true
overview: 'Axiata Digital Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Axiata Digital Labs'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axonect/axonect-2026-11-03T121447.png
security:
- kind: domain-security
  name: Axiata Digital Labs Domain Security
  slug: axonect-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: axonect
tags:
- Company
website: https://axonect.com/
---
