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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Encamp API (no public contract discovered)
  name: Encamp API
  slug: encamp-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/encamp/conformance/encamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/encamp-conformance.yml
- group: other
  href: https://artifacts.apis.io/encamp/hosts/encamp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encamp-hosts.yml
- group: other
  href: https://artifacts.apis.io/encamp/vendors/encamp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/encamp-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.encamp.com/
- group: company
  title: ''
  type: Newsroom
  url: https://encamp.com/resources/press/
- group: company
  title: ''
  type: Blog
  url: https://encamp.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/encamp/security/encamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://encamp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://encamp.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://encamp.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://encamp.com/terms-and-conditions/
coverage:
  checked: '2026-12-01'
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.encamp.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Encamp provides an environmental compliance platform that simplifies regulatory reporting for enterprises. It offers data intelligence, compliance AI, and modular solutions for EPCRA, RCRA, and industry-specific needs, helping companies improve stewardship while achieving business efficiency.
image: https://encamp.com/wp-content/uploads/2025/12/cropped-fav.png
layout: provider
modified: '2026-12-01'
name: Encamp
nav: Providers
network: true
overview: 'Encamp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Environmental, Compliance, Software-as-a-Service, Data Intelligence, and Platform.


  Encamp''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Encamp Domain Security
  slug: encamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: encamp
tags:
- Environmental
- Compliance
- Software-as-a-Service
- Data Intelligence
- Platform
website: https://encamp.com/
---
