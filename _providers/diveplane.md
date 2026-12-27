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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/diveplane/conformance/diveplane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diveplane-conformance.yml
- group: other
  href: https://artifacts.apis.io/diveplane/hosts/diveplane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diveplane-hosts.yml
- group: other
  href: https://artifacts.apis.io/diveplane/vendors/diveplane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diveplane-vendors.yml
- group: build
  href: https://artifacts.apis.io/diveplane/packages/diveplane-packages.yml
  title: ''
  type: SDKs
  url: packages/diveplane-packages.yml
- group: build
  href: https://artifacts.apis.io/diveplane/packages/diveplane-packages.yml
  title: ''
  type: Packages
  url: packages/diveplane-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.howso.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/howsoai
- group: start
  title: ''
  type: DeveloperPortal
  url: http://portal.howso.com/
- group: auth
  href: https://artifacts.apis.io/diveplane/security/diveplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diveplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.howso.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.howso.com/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.howso.com/en/latest/api_reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.howso.com/en/latest/getting_started/
- group: company
  title: ''
  type: Blog
  url: https://www.howso.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.howso.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.howso.com/privacy
coverage:
  checked: '2026-12-01'
  detail: API reference pages are rendered via JavaScript with no machine‑readable spec available.
  evidence:
  - status: 200
    url: https://docs.howso.com/en/latest/api_reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Howso (formerly Diveplane) provides an AI reasoning platform that delivers transparent, auditable machine learning outcomes. Founded in 2017, the company focuses on explainable AI, synthetic data, and AI Trust, Security, and Risk Management (AI‑TRiSM). Howso’s technology enables enterprises to run AI directly on source data without moving it, ensuring data privacy and regulatory compliance while offering deterministic, explainable results across industries such as finance, healthcare, and defense.
layout: provider
modified: '2026-11-30'
name: Howso
nav: Providers
network: true
overview: 'Howso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Reasoning, Enterprise AI, Data Analytics, Explainable AI, and Synthetic Data.


  Howso''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Howso Domain Security
  slug: diveplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diveplane
tags:
- AI Reasoning
- Enterprise AI
- Data Analytics
- Explainable AI
- Synthetic Data
- Machine Learning
- Business Intelligence
website: https://www.howso.com
---
