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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/dipole-labs/hosts/dipole-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dipole-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/dipole-labs/vendors/dipole-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dipole-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dipole-labs/security/dipole-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dipole-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dipole.com/
- group: company
  title: ''
  type: About
  url: https://dipole.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://dipole.com/news
- group: company
  title: ''
  type: Careers
  url: https://dipole.com/careers
- group: operate
  title: ''
  type: Support
  url: https://dipole.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dipole.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dipole-labs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dipole_labs
coverage:
  checked: '2026-12-15'
  detail: Dipole Labs (dipole.com, photonic switching hardware) publishes no developer docs, API reference, llms.txt or contract on its site or sitemap, and api.dipole.com / api.dipolelabs.com expose no spec; the only machine surface observed is an unadvertised streamable-HTTP MCP endpoint at dipole.com/mcp (GET answers 406 JSON-RPC "Client must accept text/event-stream") that the site never mentions, so it was not called.
  evidence:
  - status: 200
    url: https://dipole.com/
  - status: 200
    url: https://dipole.com/sitemap.xml
  - status: 404
    url: https://dipole.com/llms.txt
  - status: 406
    url: https://dipole.com/mcp
  - status: 404
    url: https://dipole.com/.well-known/oauth-protected-resource
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: 'Dipole Labs, Inc. builds photonic hardware for AI infrastructure: high-speed spatial light modulators and photonic switching that keep data center traffic between AI accelerators in the optical domain, avoiding repeated electrical-optical conversions that cost energy, latency and heat. Founded in 2026 and backed by Y Combinator, it is headquartered in Boston with R&D in San Francisco and Lausanne, Switzerland. Its site publishes company news, careers and a contact form; no public developer API or documentation is published.'
image: https://dipole.com/favicon-512.png
layout: provider
modified: '2026-12-15'
name: Dipole Labs
nav: Providers
network: true
overview: 'Dipole Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Optical Networking, AI Infrastructure, and Data Center.


  Dipole Labs'' developer surface includes support and 10 more developer resources.'
plans:
- name: Dipole Labs Plans Pricing
  plan_count: 0
  slug: dipole-labs-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Dipole Labs Rate Limits
  slug: dipole-labs-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 7.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dipole Labs Domain Security
  slug: dipole-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dipole-labs
tags:
- Company
- Photonics
- Optical Networking
- AI Infrastructure
- Data Center
- Hardware
- Y Combinator
website: https://dipole.com/
---
