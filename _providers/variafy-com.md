---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Variafy advertising and CRM integration, documented at the guides page.
  name: Variafy API
  slug: variafy-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/variafy-com/changelog/variafy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/variafy-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/variafy-com/authentication/variafy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/variafy-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/variafy-com/llms/variafy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/variafy-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/variafy-com/well-known/variafy-com-variafy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/variafy-com-variafy-security.txt
- group: auth
  href: https://artifacts.apis.io/variafy-com/well-known/variafy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/variafy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/variafy-com/well-known/variafy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/variafy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/variafy-com/hosts/variafy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/variafy-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.variafy.com/security
- group: start
  title: ''
  type: Login
  url: https://www.variafy.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.variafy.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.variafy.com/guides/claude-code-meta-ads
- group: auth
  href: https://artifacts.apis.io/variafy-com/security/variafy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/variafy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/variafy-com/security/variafy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/variafy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://variafy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.variafy.com/guides
- group: operate
  title: ''
  type: Support
  url: https://www.variafy.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.variafy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.variafy.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.variafy.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://variafy.com/mcp
  - status: 401
    url: https://www.variafy.com/mcp
  - status: 401
    url: https://variafy.com/v1/graphql
  - status: 401
    url: https://www.variafy.com/v1/graphql
  - status: 200
    url: https://variafy.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Variafy provides a platform that connects advertising results with CRM revenue data, delivering real‑time spend insights and automated account alerts. Users can integrate ad performance metrics into their CRM systems, receive AI‑driven notifications about budget thresholds, and access a free beta to test the service. The solution aims to streamline marketing spend tracking, improve revenue attribution, and enhance decision‑making for advertisers and sales teams.
image: https://www.variafy.com/assets/brand/variafy-og.png
layout: provider
modified: '2026-11-27'
name: Variafy
nav: Providers
network: true
overview: 'Variafy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, CRM, Marketing, and Analytics.


  Variafy''s developer surface includes changelog, authentication, getting-started guide, documentation, support, pricing, and 13 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Variafy Authentication
  slug: variafy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Variafy Domain Security
  slug: variafy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Variafy Vulnerability Disclosure
  slug: variafy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: variafy-com
tags:
- Company
- Advertising
- CRM
- Marketing
- Analytics
website: https://variafy.com/
---
