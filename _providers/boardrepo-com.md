---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for BoardRepo providing access to board data and markdown representations.
  name: BoardRepo API
  slug: boardrepo-api
- description: 'BoardRepo API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: BoardRepo API
  slug: boardrepo-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/boardrepo-com/rules/boardrepo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/boardrepo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/boardrepo-com/vocabulary/boardrepo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boardrepo-com-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://boardrepo.com/security
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/authentication/boardrepo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boardrepo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/boardrepo-com/conformance/boardrepo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boardrepo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boardrepo-com/llms/boardrepo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boardrepo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/well-known/boardrepo-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boardrepo-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/well-known/boardrepo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boardrepo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/boardrepo-com/well-known/boardrepo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boardrepo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/boardrepo-com/hosts/boardrepo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boardrepo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/boardrepo-com/vendors/boardrepo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boardrepo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boardrepo.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boardrepo.com/
- group: auth
  title: ''
  type: Security
  url: https://boardrepo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boardrepo.com/privacy
- group: start
  title: ''
  type: Login
  url: https://boardrepo.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://boardrepo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://boardrepo.com/connect
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/security/boardrepo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boardrepo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/security/boardrepo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boardrepo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boardrepo-com/security/boardrepo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardrepo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boardrepo.com/
- group: commercial
  href: https://artifacts.apis.io/boardrepo-com/terms/boardrepo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boardrepo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boardrepo-com/privacy/boardrepo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boardrepo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boardrepo-com/eligibility/boardrepo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boardrepo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boardrepo-com/ai-preferences/boardrepo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boardrepo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boardrepo-com/data-license/boardrepo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boardrepo-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://boardrepo.com/mcp
  - status: 200
    url: https://boardrepo.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: BoardRepo is a platform for sharing and reviewing KiCad hardware projects. Users can upload schematics and PCB designs, inspect them directly in the browser, and collaborate with teams. The service offers free core features, integrates with KiCad, and provides AI‑assistant support for design inspection.
image: https://boardrepo.com/opengraph-image.jpg
layout: provider
modified: '2026-11-02'
name: BoardRepo
nav: Providers
network: true
overview: 'BoardRepo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hardware, KI Cad, Collaboration, Open Source, and Design.


  The BoardRepo catalog on APIs.io includes 1 Spectral governance ruleset.


  BoardRepo''s developer surface includes authentication, documentation, getting-started guide, and 24 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: BoardRepo API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: boardrepo-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BoardRepo Authentication
  slug: boardrepo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BoardRepo Domain Security
  slug: boardrepo-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BoardRepo Vulnerability Disclosure
  slug: boardrepo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BoardRepo Trust Center
  slug: boardrepo-com-trust-center
  summary_line: trust center published
slug: boardrepo-com
tags:
- Hardware
- KI Cad
- Collaboration
- Open Source
- Design
website: https://boardrepo.com/
---
