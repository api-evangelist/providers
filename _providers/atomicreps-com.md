---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Docs: see what moves where before you install - Atomic Reps'
  name: Atomic Reps API
  slug: atomic-reps-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/atomicreps-com/cli/atomicreps-com-cli.yml
  title: ''
  type: CLI
  url: cli/atomicreps-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/atomicreps-com/changelog/atomicreps-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atomicreps-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://atomicreps.com/security
- group: auth
  href: https://artifacts.apis.io/atomicreps-com/well-known/atomicreps-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atomicreps-com-security.txt
- group: agent
  href: https://artifacts.apis.io/atomicreps-com/well-known/atomicreps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomicreps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/atomicreps-com/hosts/atomicreps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomicreps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomicreps-com/vendors/atomicreps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomicreps-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/atomicreps-com/packages/atomicreps-com-packages.yml
  title: ''
  type: SDKs
  url: packages/atomicreps-com-packages.yml
- group: build
  href: https://artifacts.apis.io/atomicreps-com/packages/atomicreps-com-packages.yml
  title: ''
  type: Packages
  url: packages/atomicreps-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://atomicreps.com/security
- group: start
  title: ''
  type: Login
  url: https://atomicreps.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicreps
- group: auth
  href: https://artifacts.apis.io/atomicreps-com/security/atomicreps-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atomicreps-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atomicreps-com/security/atomicreps-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atomicreps-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atomicreps-com/security/atomicreps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomicreps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomicreps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://atomicreps.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://atomicreps.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomicreps.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomicreps.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://atomicreps.com/support
- group: start
  title: ''
  type: GettingStarted
  url: https://atomicreps.com/docs/agent-quickstart
- group: commercial
  href: https://artifacts.apis.io/atomicreps-com/terms/atomicreps-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atomicreps-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atomicreps-com/privacy/atomicreps-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomicreps-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atomicreps-com/eligibility/atomicreps-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atomicreps-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atomicreps-com/ai-preferences/atomicreps-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atomicreps-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atomicreps-com/data-license/atomicreps-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atomicreps-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are public but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract is provided.
  evidence:
  - status: 200
    url: https://atomicreps.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Retrieval practice for working software engineers. Answer one real question about something you already know, from memory, then read why the right answer is right, so you can explain the code you ship even when AI helped write it.
image: https://atomicreps.com/atomic-reps-avatar.png
layout: provider
modified: '2026-11-02'
name: Atomic Reps AB
nav: Providers
network: true
overview: 'Atomic Reps AB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Education, Artificial Intelligence, Software Engineering, and Sweden.


  Atomic Reps AB''s developer surface includes CLI, changelog, documentation, pricing, support, getting-started guide, and 21 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    base: 31.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomicreps-com/atomicreps-com-2026-12-08T193209.png
security:
- kind: authentication
  name: Atomic Reps AB Authentication
  slug: atomicreps-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Atomic Reps AB Domain Security
  slug: atomicreps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Atomic Reps AB Vulnerability Disclosure
  slug: atomicreps-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Atomic Reps AB Trust Center
  slug: atomicreps-com-trust-center
  summary_line: trust center published
slug: atomicreps-com
tags:
- Developer Tools
- Education
- Artificial Intelligence
- Software Engineering
- Sweden
website: https://atomicreps.com/
---
