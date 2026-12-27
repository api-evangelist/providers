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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Curavit Clinical Research API
  name: Curavit API
  slug: curavit-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/curavit/hosts/curavit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curavit-hosts.yml
- group: other
  href: https://artifacts.apis.io/curavit/vendors/curavit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curavit-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://curavit.io/about/press/
- group: other
  title: ''
  type: Leadership
  url: https://curavit.io/about/leadership/
- group: auth
  href: https://artifacts.apis.io/curavit/security/curavit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curavit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curavit.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curavit.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curavit.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/curavit/terms/curavit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curavit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curavit/privacy/curavit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curavit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curavit/eligibility/curavit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curavit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curavit/ai-preferences/curavit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curavit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curavit/data-license/curavit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curavit-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: The Curavit website provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://curavit.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Curavit Clinical Research is a remote clinical site and contract research organization (CRO) that designs, develops, and executes decentralized clinical trials. Founded in 2019 and based in Boston, Curavit offers feasibility, protocol development, virtual site technology, and end‑to‑end trial management services for sponsors across therapeutics, diagnostics, medical devices, and digital health. Their platform integrates regulatory guidance, participant‑centric tools, and scalable recruitment to accelerate study timelines and improve data quality.
image: https://curavit.io/wp-content/uploads/2025/07/Screen-Shot-2025-06-24-at-1.23.00-PM.png
layout: provider
modified: '2026-10-12'
name: Curavit
nav: Providers
network: true
overview: Curavit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRO, Clinical Trials, Decentralized, and Remote.
random_paper: 6
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curavit/curavit-2026-11-03T125824.png
security:
- kind: domain-security
  name: Curavit Domain Security
  slug: curavit-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: curavit
tags:
- Company
- CRO
- Clinical Trials
- Decentralized
- Remote
website: https://curavit.io
---
