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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/indigobiosciences/hosts/indigobiosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indigobiosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/indigobiosciences/vendors/indigobiosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indigobiosciences-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indigobiosciences.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indigobiosciences.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://indigobiosciences.com/about-indigo/key-personnel/management/
- group: company
  title: ''
  type: Blog
  url: https://blog.indigobiosciences.com
- group: auth
  href: https://artifacts.apis.io/indigobiosciences/security/indigobiosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indigobiosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indigobiosciences.com
coverage:
  checked: '2026-12-04'
  detail: The provider website contains no machine‑readable API specification or documentation pages.
  evidence:
  - status: 200
    url: https://indigobiosciences.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Indigobiosciences provides in‑vitro assay kits and services for drug discovery, toxicology, and environmental testing. Their portfolio includes reporter‑gene assay kits, custom assay development, mechanistic toxicology screening, endocrine disruptor testing, and water‑reuse applications. They serve academic, biotech, and pharmaceutical customers worldwide, offering both off‑the‑shelf products and tailored services to accelerate research and safety assessment.
image: https://indigobiosciences.com/wp-content/uploads/2026/07/IL-6R-Inhibition-Assay-1019x1024.jpg
layout: provider
modified: '2026-12-04'
name: Indigobiosciences
nav: Providers
network: true
overview: 'Indigobiosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Drug Discovery, Toxicology, Environmental Testing, and In Vitro Assays.


  Indigobiosciences'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indigobiosciences/indigobiosciences-2026-12-08T220410.png
security:
- kind: domain-security
  name: Indigobiosciences Domain Security
  slug: indigobiosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indigobiosciences
tags:
- Biotechnology
- Drug Discovery
- Toxicology
- Environmental Testing
- In Vitro Assays
website: https://indigobiosciences.com
---
