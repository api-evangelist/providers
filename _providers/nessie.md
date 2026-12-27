---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nessie provides a shared AI context and memory platform with a developer API documented at the Nessie Docs site.
  name: Nessie API
  slug: nessie-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nessie/plans/nessie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nessie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nessie/changelog/nessie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nessie-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nessie/security/nessie-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nessie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nessie/authentication/nessie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nessie-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nessie/llms/nessie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nessie-llms.txt
- group: auth
  href: https://artifacts.apis.io/nessie/well-known/nessie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nessie-security.txt
- group: agent
  href: https://artifacts.apis.io/nessie/well-known/nessie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nessie-well-known.yml
- group: other
  href: https://artifacts.apis.io/nessie/hosts/nessie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nessie-hosts.yml
- group: other
  href: https://artifacts.apis.io/nessie/vendors/nessie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nessie-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nessielabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nessielabs.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nessielabs.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://nessielabs.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://nessielabs.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://nessielabs.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://nessielabs.com/docs/setup
- group: auth
  href: https://artifacts.apis.io/nessie/security/nessie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nessie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nessie/security/nessie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nessie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nessielabs.com/
created: '2026-12-23'
description: Nessie provides a shared AI context and memory platform that integrates across large language model assistants such as ChatGPT, Claude, Codex, and Cursor. It enables unified context sharing, skill management, and secure collaboration for teams, offering features like multi‑agent session indexing, encrypted storage, and compliance with SOC 2 Type I. Backed by Y Combinator, Nessie targets enterprises seeking to centralize AI‑driven workflows while maintaining data privacy and governance.
image: https://nessielabs.com/og.png
layout: provider
modified: '2026-12-23'
name: Nessie
nav: Providers
network: true
overview: 'Nessie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Context Sharing, and Enterprise.


  Nessie''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Nessie Plans Pricing
  plan_count: 3
  slug: nessie-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nessie Authentication
  slug: nessie-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nessie Domain Security
  slug: nessie-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nessie Vulnerability Disclosure
  slug: nessie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nessie
tags:
- Company
- Artificial Intelligence
- Collaboration
- Context Sharing
- Enterprise
website: https://nessielabs.com/
---
