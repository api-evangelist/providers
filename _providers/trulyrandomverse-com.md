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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/trulyrandomverse-com/security/trulyrandomverse-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trulyrandomverse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trulyrandomverse-com/security/trulyrandomverse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trulyrandomverse-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trulyrandomverse-com/llms/trulyrandomverse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trulyrandomverse-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trulyrandomverse-com/well-known/trulyrandomverse-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trulyrandomverse-com-security.txt
- group: agent
  href: https://artifacts.apis.io/trulyrandomverse-com/well-known/trulyrandomverse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trulyrandomverse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trulyrandomverse-com/hosts/trulyrandomverse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trulyrandomverse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trulyrandomverse-com/vendors/trulyrandomverse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trulyrandomverse-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/STEPBible
- group: auth
  href: https://artifacts.apis.io/trulyrandomverse-com/security/trulyrandomverse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trulyrandomverse-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://trulyrandomverse.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trulyrandomverse.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trulyrandomverse.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://trulyrandomverse.com/contact
coverage:
  checked: '2026-11-27'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found despite the public website being reachable.
  evidence:
  - status: 200
    url: https://trulyrandomverse.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: TrulyRandomVerse is an independent Bible resource offering random verses from 46 translations in 40 languages, comprehensive study tools, commentary from church fathers and modern scholars, and AI-powered assistance. The site provides daily devotionals, ten‑list reading plans, strong’s concordance, apocrypha, and a suite of interactive features such as quizzes, crosswords, and visualizations, all without requiring user accounts.
image: https://trulyrandomverse.com/ogimage.png?brand=20261109a
layout: provider
modified: '2026-11-27'
name: Truly Random Verse
nav: Providers
network: true
overview: Truly Random Verse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bible, Religion, Study Tools, Artificial Intelligence, and Open Source.
random_paper: 10
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truly Random Verse Domain Security
  slug: trulyrandomverse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Truly Random Verse Vulnerability Disclosure
  slug: trulyrandomverse-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trulyrandomverse-com
tags:
- Bible
- Religion
- Study Tools
- Artificial Intelligence
- Open Source
website: https://trulyrandomverse.com/
---
