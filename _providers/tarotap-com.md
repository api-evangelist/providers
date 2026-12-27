---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
api_count: 1
apis:
- description: Tarotap provides AI-powered tarot card readings online, offering free instant interpretations for love, career, and daily guidance.
  name: Tarotap API
  slug: tarotap-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tarotap-com/plans/tarotap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tarotap-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://tarotap.com/en/security-policy
- group: agent
  href: https://artifacts.apis.io/tarotap-com/llms/tarotap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tarotap-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tarotap-com/well-known/tarotap-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tarotap-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tarotap-com/well-known/tarotap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tarotap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tarotap-com/hosts/tarotap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tarotap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tarotap-com/vendors/tarotap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tarotap-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tarotap
- group: auth
  href: https://artifacts.apis.io/tarotap-com/security/tarotap-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tarotap-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarotap-com/security/tarotap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarotap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tarotap.com/
- group: company
  title: ''
  type: Blog
  url: https://tarotap.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tarotap.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tarotap.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tarotap.com/terms-of-service
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on api.tarotap.com or tarotap.com.
  evidence:
  - status: 404
    url: https://api.tarotap.com/openapi.json
  - status: 404
    url: https://api.tarotap.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Tarotap provides AI-powered tarot card readings online, offering free instant interpretations for love, career, and daily guidance. Users can access various spreads, ask specific questions, and explore personalized insights without registration, supported by multilingual interfaces and mobile apps.
image: https://tarotap.com/zh-TW/opengraph-image?ad6213ac07e22ef0
layout: provider
modified: '2026-11-25'
name: Tarotap
nav: Providers
network: true
overview: 'Tarotap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tarot, Reading, and Free.


  Tarotap''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Tarotap Plans Pricing
  plan_count: 2
  slug: tarotap-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 18.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tarotap Domain Security
  slug: tarotap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tarotap Vulnerability Disclosure
  slug: tarotap-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tarotap-com
tags:
- Company
- Artificial Intelligence
- Tarot
- Reading
- Free
website: https://tarotap.com/
---
