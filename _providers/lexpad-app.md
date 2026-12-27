---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API documentation for Lexpad, an AI‑powered vocabulary notebook. The docs are public HTML but no machine‑readable contract was found.
  name: Lexpad API
  slug: lexpad-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lexpad-app/plans/lexpad-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexpad-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lexpad-app/changelog/lexpad-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lexpad-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lexpad-app/llms/lexpad-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexpad-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexpad-app/well-known/lexpad-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexpad-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexpad-app/hosts/lexpad-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexpad-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexpad-app/vendors/lexpad-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexpad-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lexpad.app/terms
- group: operate
  title: ''
  type: Support
  url: https://lexpad.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexpad.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lexpad.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rezapirighadim
- group: docs
  title: ''
  type: Documentation
  url: https://lexpad.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://lexpad.app/changelog
- group: auth
  href: https://artifacts.apis.io/lexpad-app/security/lexpad-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexpad-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexpad.app/
coverage:
  checked: '2026-11-15'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://lexpad.app/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lexpad is an AI‑powered vocabulary notebook that uses spaced‑repetition to help users learn and retain words across 81 languages. The web app, desktop clients and mobile apps sync across devices, offering free core features and a Pro tier with AI tutoring, unlimited AI‑generated cards, and advanced practice tools. The service emphasizes privacy, never selling user data, and provides export options for personal data.
image: https://lexpad.app/assets/og-20260926.png
layout: provider
modified: '2026-11-15'
name: Lexpad
nav: Providers
network: true
overview: 'Lexpad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vocabulary, Artificial Intelligence, Language Learning, and Education.


  Lexpad''s developer surface includes changelog, support, pricing, documentation, and 11 more developer resources.'
plans:
- name: Lexpad Plans Pricing
  plan_count: 3
  slug: lexpad-app-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexpad-app/lexpad-app-2026-12-08T224522.png
security:
- kind: domain-security
  name: Lexpad Domain Security
  slug: lexpad-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lexpad-app
tags:
- Company
- Vocabulary
- Artificial Intelligence
- Language Learning
- Education
website: https://lexpad.app/
---
