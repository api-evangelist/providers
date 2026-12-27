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
  band: agent-ready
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AI Agent API provides endpoints for interacting with the GoodbyeMatrix platform, including asset management, residency assistance, and investment services. It is described in the technical referen
  name: GoodbyeMatrix AI Agent API
  slug: ai-agent-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/goodbyematrix-com/mcp/goodbyematrix-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/goodbyematrix-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/goodbyematrix-com/llms/goodbyematrix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodbyematrix-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/goodbyematrix-com/well-known/goodbyematrix-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodbyematrix-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/goodbyematrix-com/well-known/goodbyematrix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodbyematrix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodbyematrix-com/hosts/goodbyematrix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodbyematrix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodbyematrix-com/vendors/goodbyematrix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodbyematrix-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goodbyematrix-com/security/goodbyematrix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodbyematrix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodbyematrix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://goodbyematrix.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://ai.goodbyematrix.com/cbi/api/agent/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://goodbyematrix.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodbyematrix.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodbyematrix.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://goodbyematrix.com/en/pricing-api/
- group: commercial
  href: https://artifacts.apis.io/goodbyematrix-com/terms/goodbyematrix-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodbyematrix-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodbyematrix-com/privacy/goodbyematrix-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodbyematrix-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodbyematrix-com/eligibility/goodbyematrix-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodbyematrix-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodbyematrix-com/ai-preferences/goodbyematrix-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodbyematrix-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodbyematrix-com/data-license/goodbyematrix-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodbyematrix-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Docs at https://ai.goodbyematrix.com are behind a Cloudflare Access login page.
  evidence:
  - status: 302
    url: https://ai.goodbyematrix.com
  reason: partner-login
  state: gated
created: '2026-10-30'
description: GoodbyeMatrix helps entrepreneurs, investors and digital nomads grow and protect wealth, reduce taxes legally, obtain second residencies and citizenships, and access offshore banking and investment services worldwide. It offers strategic offshore solutions, gold storage, and global lifestyle guidance.
image: https://mlbgycir5pim.i.optimole.com/cb:rsPN~537d5/w:auto/h:auto/q:mauto/g:sm/https://goodbyematrix.com/wp-content/uploads/2022/07/schweiz-1-scaled.jpg
layout: provider
modified: '2026-10-30'
name: goodbyematrix-com
nav: Providers
network: true
overview: 'goodbyematrix-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wealth, Offshore, Tax-Reduction, Citizenship, and Investment.


  goodbyematrix-com''s developer surface includes documentation, API reference, engineering blog, pricing, and 15 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 21.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodbyematrix-com/goodbyematrix-com-2026-11-03T132931.png
security:
- kind: domain-security
  name: goodbyematrix-com Domain Security
  slug: goodbyematrix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodbyematrix-com
tags:
- Wealth
- Offshore
- Tax-Reduction
- Citizenship
- Investment
website: https://goodbyematrix.com/
---
