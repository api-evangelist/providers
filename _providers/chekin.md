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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/chekin/llms/chekin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chekin-llms.txt
- group: agent
  href: https://artifacts.apis.io/chekin/well-known/chekin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chekin-well-known.yml
- group: other
  href: https://artifacts.apis.io/chekin/hosts/chekin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chekin-hosts.yml
- group: other
  href: https://artifacts.apis.io/chekin/vendors/chekin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chekin-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://chekin.com/sdk/
- group: start
  title: ''
  type: Login
  url: https://chekin.com/onboarding/login/
- group: auth
  href: https://artifacts.apis.io/chekin/security/chekin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chekin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chekin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chekin.com/en/sdk/
- group: docs
  title: ''
  type: Documentation
  url: https://chekin.com/en/sdk/
- group: docs
  title: ''
  type: APIReference
  url: https://chekin.com/en/sdk/
- group: start
  title: ''
  type: GettingStarted
  url: https://chekin.com/en/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.chekin.com/en
- group: company
  title: ''
  type: Blog
  url: https://chekin.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://chekin.com/en/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chekin.com/en/terms/
- group: commercial
  href: https://artifacts.apis.io/chekin/terms/chekin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chekin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chekin/eligibility/chekin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chekin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chekin/ai-preferences/chekin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chekin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chekin/data-license/chekin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chekin-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://docs.chekin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Chekin provides a comprehensive online check‑in platform for hospitality businesses, automating guest registration, identity verification, e‑invoicing, tax compliance and remote key access. Their solution includes a developer SDK and API that enable property managers to integrate check‑in, compliance reporting and payment processing into their own systems, supporting multi‑language and multi‑country regulations.
image: https://chekin.com/wp-content/uploads/2021/02/social-e1619167787636.jpg
layout: provider
modified: '2026-10-27'
name: Chekin
nav: Providers
network: true
overview: 'Chekin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Check-in, Compliance, and SDK.


  Chekin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chekin/chekin-2026-11-03T123940.png
security:
- kind: domain-security
  name: Chekin Domain Security
  slug: chekin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chekin
tags:
- Hospitality
- Check-in
- Compliance
- SDK
website: https://chekin.com/
---
