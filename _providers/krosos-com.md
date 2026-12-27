---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.krosos.com
  baseurl_source: declared
  description: 'Krosos API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Krosos API
  slug: krosos-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/krosos-com/plans/krosos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krosos-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/krosos-com/rules/krosos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/krosos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/krosos-com/vocabulary/krosos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/krosos-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/krosos-com/conformance/krosos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/krosos-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/krosos-com/well-known/krosos-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krosos-com-security.txt
- group: auth
  href: https://artifacts.apis.io/krosos-com/well-known/krosos-com-demo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krosos-com-demo-security.txt
- group: auth
  href: https://artifacts.apis.io/krosos-com/well-known/krosos-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krosos-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/krosos-com/well-known/krosos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krosos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/krosos-com/hosts/krosos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krosos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/krosos-com/vendors/krosos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krosos-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krosos.com/terms
- group: auth
  title: ''
  type: Security
  url: https://krosos.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krosos.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://krosos.com/pricing
- group: start
  title: ''
  type: Login
  url: https://krosos.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://krosos.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://krosos.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://krosos.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://krosos.com/docs/enable-banking-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Krosos
- group: auth
  href: https://artifacts.apis.io/krosos-com/security/krosos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/krosos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/krosos-com/security/krosos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krosos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krosos.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/krosos/krosos-mcp
coverage:
  checked: '2026-11-14'
  detail: Provider's documentation is HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 0
    url: https://api.krosos.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Krosos provides a privacy‑first net‑worth tracking platform for European investors. It aggregates data from brokers, banks, exchanges and crypto wallets into a read‑only private database, offering tax calculations, forecasting and detailed asset breakdowns. Users can choose hosted EU services or a fully offline desktop app, with encryption‑by‑design and no server‑side access to personal data.
image: https://krosos.com/og-image.png
layout: provider
modified: '2026-11-14'
name: Krosos
nav: Providers
network: true
overview: 'Krosos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Net Worth, Privacy, and European.


  The Krosos catalog on APIs.io includes 1 Spectral governance ruleset.


  Krosos'' developer surface includes pricing, documentation, changelog, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: Krosos Plans Pricing
  plan_count: 4
  slug: krosos-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Krosos API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: krosos-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 35.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 29.5
    discoverability: 76.8
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krosos-com/krosos-com-2026-12-08T223503.png
security:
- kind: domain-security
  name: Krosos Domain Security
  slug: krosos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Krosos Vulnerability Disclosure
  slug: krosos-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: krosos-com
tags:
- Company
- Fintech
- Net Worth
- Privacy
- European
- Tax
website: https://krosos.com/
---
