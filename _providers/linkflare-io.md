---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Linkflare Agentic Access
  operation_count: 5
  slug: linkflare-io-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Public and authenticated REST API for Linkflare.
  name: Linkflare API
  slug: linkflare-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/linkflare-io/agentic-access/linkflare-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkflare-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkflare-io/plans/linkflare-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkflare-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkflare-io/rules/linkflare-io-rules.yml
  title: ''
  type: Spectral
  url: rules/linkflare-io-rules.yml
- group: design
  href: https://artifacts.apis.io/linkflare-io/errors/linkflare-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkflare-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkflare-io/conformance/linkflare-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkflare-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkflare-io/llms/linkflare-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkflare-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkflare-io/well-known/linkflare-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkflare-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkflare-io/hosts/linkflare-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkflare-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkflare-io/vendors/linkflare-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkflare-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkflare.io/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linkflare.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkflare.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://linkflare.io/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://linkflare.io/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://linkflare.io/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://linkflare.io/docs/import/
- group: auth
  href: https://artifacts.apis.io/linkflare-io/authentication/linkflare-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkflare-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkflare-io/security/linkflare-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkflare-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkflare.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkflare.io/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Linkflare provides a universal bookmark manager that lets users save, organize, and revisit web content across devices. Built with a focus on privacy, the service stores data in the EU, does not sell user information, and offers subscription and ad‑supported plans. Backed by skycraft GmbH, Linkflare aims for long‑term sustainability, offering features like AI‑generated tags, offline reading, and smart collections for articles, recipes, movies, and more.
image: https://linkflare.io/img/article-introducing-linkflare.webp
layout: provider
modified: '2026-11-17'
name: Linkflare
nav: Providers
network: true
overview: 'Linkflare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bookmark Manager, Knowledge Base, Wishlist, Reading, and Privacy.


  The Linkflare catalog on APIs.io includes 1 Spectral governance ruleset.


  Linkflare''s developer surface includes pricing, documentation, changelog, getting-started guide, authentication, and 15 more developer resources.'
plans:
- name: Linkflare Plans Pricing
  plan_count: 2
  slug: linkflare-io-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Linkflare API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: linkflare-io-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkflare-io/linkflare-io-2026-12-08T224830.png
security:
- kind: authentication
  name: Linkflare Authentication
  slug: linkflare-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Linkflare Domain Security
  slug: linkflare-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: linkflare-io
tags:
- Bookmark Manager
- Knowledge Base
- Wishlist
- Reading
- Privacy
website: https://linkflare.io/
---
