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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/valetvoisin-ch/llms/valetvoisin-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valetvoisin-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/valetvoisin-ch/mcp/valetvoisin-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/valetvoisin-ch-mcp.yml
- group: other
  href: https://artifacts.apis.io/valetvoisin-ch/hosts/valetvoisin-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valetvoisin-ch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/valetvoisin-ch/security/valetvoisin-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valetvoisin-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valetvoisin.ch/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://valetvoisin.ch/mcp
  - status: 200
    url: https://valetvoisin.ch/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: ValetVoisin is a neighbourhood concierge platform currently in a pre‑launch testing phase for the Swiss cities of Lausanne, Fribourg and Veysey. The service offers on‑demand estimates and bookings for various home services, operating with dummy data and test‑mode payments. Testers access the site via a simple password, and all personal data handling is under review for GDPR compliance. The platform emphasizes security with hashed passwords and two‑factor authentication, while the site is hosted on a European cloud server. Future plans include full HTTPS, legal review of privacy policies, and public launch.
image: https://valetvoisin.ch/opengraph-image?b386ed8a972370c6
layout: provider
mcp_servers:
- description: Remote MCP server at valetvoisin.ch.
  name: ValetVoisin MCP Server
  slug: valetvoisin-ch-mcp-yml
modified: '2026-11-27'
name: ValetVoisin
nav: Providers
network: true
overview: ValetVoisin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Concierge, Swiss, Pre-Launch, and Home Services.
random_paper: 12
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ValetVoisin Domain Security
  slug: valetvoisin-ch-domain-security
  summary_line: TLSv1.3 · HSTS
slug: valetvoisin-ch
tags:
- Company
- Concierge
- Swiss
- Pre-Launch
- Home Services
website: https://valetvoisin.ch/
---
