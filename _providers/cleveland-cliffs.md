---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Batch EDI trading-partner interface for outside processors at Burns Harbor, Cleveland, Indiana Harbor and Kote, compliant with ANSI ASC X12 version 4010 over SFTP or an IBM Sterling VAN. Cleveland-Cli
  name: Cleveland-Cliffs EDI (ANSI X12 4010)
  slug: edi
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/cleveland-cliffs/security/cleveland-cliffs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleveland-cliffs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleveland-cliffs
- group: company
  title: ''
  type: Website
  url: https://www.clevelandcliffs.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.clevelandcliffs.com/investors
- group: other
  title: ''
  type: Sustainability
  url: https://www.clevelandcliffs.com/sustainability
- group: company
  title: ''
  type: Newsroom
  url: https://www.clevelandcliffs.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.clevelandcliffs.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.clevelandcliffs.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clevelandcliffs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clevelandcliffs.com/disclaimer
- group: company
  title: ''
  type: Blog
  url: https://www.clevelandcliffs.com/news/news-releases/rss
- group: docs
  title: ''
  type: Documentation
  url: https://www.clevelandcliffs.com/doing-business/for-outside-processors
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clevelandcliffs.com/doing-business/for-customers
- group: auth
  title: ''
  type: Compliance
  url: https://www.clevelandcliffs.com/doing-business/product-compliance
- group: agent
  href: https://artifacts.apis.io/cleveland-cliffs/well-known/cleveland-cliffs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleveland-cliffs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cleveland-cliffs/well-known/cleveland-cliffs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cleveland-cliffs-security.txt
- group: auth
  href: https://artifacts.apis.io/cleveland-cliffs/authentication/cleveland-cliffs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleveland-cliffs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleveland-cliffs/scopes/cleveland-cliffs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cleveland-cliffs-scopes.yml
- group: design
  href: https://artifacts.apis.io/cleveland-cliffs/conformance/cleveland-cliffs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleveland-cliffs-conformance.yml
- group: design
  href: https://artifacts.apis.io/cleveland-cliffs/conventions/cleveland-cliffs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleveland-cliffs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleveland-cliffs/lifecycle/cleveland-cliffs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleveland-cliffs-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/cleveland-cliffs/plans/cleveland-cliffs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleveland-cliffs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cleveland-cliffs/rate-limits/cleveland-cliffs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleveland-cliffs-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cleveland-cliffs/security/cleveland-cliffs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cleveland-cliffs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clevelandcliffs.com/security.txt
- group: agent
  href: https://artifacts.apis.io/cleveland-cliffs/llms/cleveland-cliffs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleveland-cliffs-llms.txt
- group: other
  href: https://artifacts.apis.io/cleveland-cliffs/privacy/cleveland-cliffs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleveland-cliffs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleveland-cliffs/compliance/cleveland-cliffs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleveland-cliffs-compliance.yml
created: '2026-03-21'
description: 'Cleveland-Cliffs is North America''s largest flat-rolled steel producer and supplier of iron ore pellets, operating an integrated business spanning mining, steelmaking, and downstream finishing for the automotive, infrastructure, and manufacturing markets. Cleveland-Cliffs does not publish a public developer portal, an OpenAPI/GraphQL contract, or any general-purpose REST API. Its documented machine-to-machine surface is batch EDI: ANSI ASC X12 version 4010 over SFTP or an IBM Sterling VAN, with 23 implementation guidelines and an X12 testing template published as public downloads for outside processors at Burns Harbor, Cleveland, Indiana Harbor and Kote. Its transactional applications (Outside Processors Portal, iSupplier, Customer Service Center, Vendor Inquiry) are login-gated, and the only machine-readable discovery documents it serves are OIDC and RFC 8414 metadata on its own Okta tenant at login.clevelandcliffs.com plus an RFC 9116 security.txt.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleveland-cliffs.png
layout: provider
modified: '2026-09-05'
name: Cleveland-Cliffs
nav: Providers
network: true
overview: 'Cleveland-Cliffs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Iron Ore, Manufacturing, Mining, and Steel.


  Cleveland-Cliffs'' developer surface includes engineering blog, documentation, pricing, authentication, and 24 more developer resources.'
plans:
- name: Cleveland-Cliffs Plans Pricing
  plan_count: 0
  slug: cleveland-cliffs-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Cleveland-Cliffs Rate Limits
  slug: cleveland-cliffs-rate-limits
scopes:
- name: Cleveland-Cliffs Scopes
  scope_count: 7
  slug: cleveland-cliffs-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 24.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 29.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleveland-cliffs/cleveland-cliffs-2026-06-20T174506.png
security:
- kind: authentication
  name: Cleveland-Cliffs Authentication
  slug: cleveland-cliffs-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Cleveland-Cliffs Domain Security
  slug: cleveland-cliffs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cleveland-Cliffs Vulnerability Disclosure
  slug: cleveland-cliffs-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cleveland-cliffs
tags:
- Automotive
- Iron Ore
- Manufacturing
- Mining
- Steel
- Steelmaking
- Supply Chain
website: https://www.clevelandcliffs.com
---
