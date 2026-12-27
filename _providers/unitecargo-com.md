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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/unitecargo-com/llms/unitecargo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitecargo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/unitecargo-com/well-known/unitecargo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unitecargo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unitecargo-com/hosts/unitecargo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unitecargo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unitecargo-com/vendors/unitecargo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unitecargo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unitecargo-com/security/unitecargo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitecargo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitecargo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unitecargo.com/about-unitecargo
- group: start
  title: ''
  type: GettingStarted
  url: https://unitecargo.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://unitecargo.com/logistics-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unitecargo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unitecargo.com/disclaimer
- group: operate
  title: ''
  type: Support
  url: https://unitecargo.com/contact
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite API reference page.
  evidence:
  - status: 404
    url: https://unitecargo.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Unite Cargo Logistics operates a free national directory connecting U.S. manufacturers with verified logistics providers. Powered by Aiurion Inc., the platform aims to simplify sourcing, increase visibility, and reduce friction in the domestic manufacturing ecosystem, offering direct B2B connections without middlemen or fees. Established in 2024, it focuses on strengthening America’s supply chain through AI‑driven verification and a 100% American network of carriers, freight forwarders, and warehousing services.
image: https://unitecargo.com/og-image.jpg
layout: provider
modified: '2026-11-27'
name: Unite Cargo Logistics
nav: Providers
network: true
overview: 'Unite Cargo Logistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Directory, B2B, American, and Supply Chain.


  Unite Cargo Logistics'' developer surface includes documentation, getting-started guide, engineering blog, support, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unite Cargo Logistics Domain Security
  slug: unitecargo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unitecargo-com
tags:
- Logistics
- Directory
- B2B
- American
- Supply Chain
website: https://unitecargo.com/
---
