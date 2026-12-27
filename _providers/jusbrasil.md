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
- description: Public API offering access to legal data and documents as described on Jusbrasil website.
  name: Jusbrasil API
  slug: jusbrasil-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jusbrasil/security/jusbrasil-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jusbrasil-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jusbrasil/llms/jusbrasil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jusbrasil-llms.txt
- group: auth
  href: https://artifacts.apis.io/jusbrasil/well-known/jusbrasil-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jusbrasil-security.txt
- group: agent
  href: https://artifacts.apis.io/jusbrasil/well-known/jusbrasil-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jusbrasil-well-known.yml
- group: other
  href: https://artifacts.apis.io/jusbrasil/hosts/jusbrasil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jusbrasil-hosts.yml
- group: other
  href: https://artifacts.apis.io/jusbrasil/vendors/jusbrasil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jusbrasil-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jusbrasil
- group: auth
  href: https://artifacts.apis.io/jusbrasil/security/jusbrasil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jusbrasil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jusbrasil/security/jusbrasil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jusbrasil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jusbrasil.com.br
coverage:
  checked: '2026-12-05'
  detail: The main site renders content via JavaScript, preventing automated retrieval of machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.jusbrasil.com.br/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Jusbrasil is a Brazilian legal technology platform that provides public access to judicial processes, court decisions, and legal documents. It offers tools for individuals and businesses to search, monitor, and analyze legal cases, as well as services for lawyers to manage client matters. The site aggregates data from courts across Brazil, simplifying legal research and enabling users to stay informed about legal proceedings affecting them.
layout: provider
modified: '2026-12-04'
name: Jusbrasil
nav: Providers
network: true
overview: Jusbrasil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Brazil, Judicial Data, and Search.
random_paper: 15
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jusbrasil Domain Security
  slug: jusbrasil-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Jusbrasil Vulnerability Disclosure
  slug: jusbrasil-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jusbrasil
tags:
- Legal Tech
- Brazil
- Judicial Data
- Search
website: https://www.jusbrasil.com.br
---
