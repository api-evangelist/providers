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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ListingGood Agentic Access
  operation_count: 2
  slug: listinggood-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: API for ListingGood providing listing generation and compliance tools.
  name: ListingGood API
  slug: listinggood-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/listinggood-com/agentic-access/listinggood-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listinggood-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/listinggood-com/rules/listinggood-com-rules.yml
  title: ''
  type: Spectral
  url: rules/listinggood-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/listinggood-com/changelog/listinggood-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/listinggood-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/listinggood-com/authentication/listinggood-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listinggood-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/listinggood-com/conformance/listinggood-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listinggood-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listinggood-com/llms/listinggood-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listinggood-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/listinggood-com/well-known/listinggood-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listinggood-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/listinggood-com/hosts/listinggood-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listinggood-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://listinggood.com/changelog
- group: auth
  href: https://artifacts.apis.io/listinggood-com/security/listinggood-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listinggood-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listinggood.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listinggood.com/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listinggood.com/docs/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://listinggood.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://listinggood.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://listinggood.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://listinggood.com/blog
created: '2026-11-17'
description: ListingGood provides AI-powered tools for Amazon sellers to generate compliant product listings, titles, bullet points, and A+ content across multiple marketplaces. Built by the Dede Group with 15 years of Amazon selling experience, it offers free scans, compliance checks, and recommendation engines to help sellers improve visibility and avoid policy violations. The platform supports 16 Amazon marketplaces and includes a knowledge base, blog, and developer resources.
layout: provider
modified: '2026-11-17'
name: ListingGood
nav: Providers
network: true
overview: 'ListingGood is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Artificial Intelligence, Amazon, Listings, and Compliance.


  The ListingGood catalog on APIs.io includes 1 Spectral governance ruleset.


  ListingGood''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, and 12 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: ListingGood API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: listinggood-com-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listinggood-com/listinggood-com-2026-12-08T224920.png
security:
- kind: authentication
  name: ListingGood Authentication
  slug: listinggood-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ListingGood Domain Security
  slug: listinggood-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: listinggood-com
tags:
- E-Commerce
- Artificial Intelligence
- Amazon
- Listings
- Compliance
website: https://listinggood.com/
---
