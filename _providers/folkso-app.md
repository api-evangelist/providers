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
api_count: 1
apis:
- description: API documented at Folkso guides page
  name: Folkso API
  slug: folkso-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/folkso-app/changelog/folkso-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/folkso-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/folkso-app/conformance/folkso-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/folkso-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/folkso-app/llms/folkso-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/folkso-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/folkso-app/well-known/folkso-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/folkso-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/folkso-app/hosts/folkso-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/folkso-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/folkso-app/vendors/folkso-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/folkso-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://folkso.app/terms
- group: operate
  title: ''
  type: Support
  url: https://folkso.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://folkso.app/privacy
- group: start
  title: ''
  type: Login
  url: https://folkso.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://folkso.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://folkso.app/changelog
- group: auth
  href: https://artifacts.apis.io/folkso-app/security/folkso-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folkso-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://folkso.app/
coverage:
  checked: '2026-11-08'
  detail: Documentation pages exist but no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://folkso.app/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Folkso is a platform that leverages large language models like ChatGPT, Claude, and Grok to help users discover people open to offers. By entering a brief request, the service returns AI‑curated profiles of individuals who might be interested, enabling businesses and recruiters to reach out efficiently. The service is free, web‑based, and emphasizes privacy with optional contact details. It aims to streamline networking and talent acquisition through AI recommendations.
image: https://folkso.app/og/home-en.png?v=20261017-text
layout: provider
modified: '2026-11-08'
name: Folkso
nav: Providers
network: true
overview: 'Folkso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Networking, Recruiting, and Free.


  Folkso''s developer surface includes changelog, support, documentation, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 18.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/folkso-app/folkso-app-2026-12-08T210336.png
security:
- kind: domain-security
  name: Folkso Domain Security
  slug: folkso-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: folkso-app
tags:
- Company
- Artificial Intelligence
- Networking
- Recruiting
- Free
website: https://folkso.app/
---
