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
- description: Public API providing scam detection services. Documentation is limited to a public MCP endpoint; no machine‑readable OpenAPI/AsyncAPI spec is available.
  name: Scamchecker API
  slug: scamchecker-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scamchecker-nl/llms/scamchecker-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scamchecker-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/scamchecker-nl/hosts/scamchecker-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scamchecker-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/scamchecker-nl/vendors/scamchecker-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scamchecker-nl-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://scamchecker.nl/support
- group: auth
  href: https://artifacts.apis.io/scamchecker-nl/security/scamchecker-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scamchecker-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scamchecker.nl/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scamchecker.nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scamchecker.nl/voorwaarden
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found; only a public MCP endpoint is documented.
  evidence:
  - status: 405
    url: https://scamchecker.nl/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scamchecker provides a free, no‑account service for Dutch and Belgian users to check whether messages, links, emails or SMS are fraudulent. Users paste text, a URL or a screenshot and within a minute receive a detailed analysis highlighting suspicious elements, phishing tactics and recommended actions. The platform also offers a public MCP endpoint for integration, a link‑checker, examples of recent scams, and a privacy‑focused approach that does not store submitted content.
image: https://scamchecker.nl/og/scamchecker.png
layout: provider
modified: '2026-11-23'
name: Scamchecker
nav: Providers
network: true
overview: 'Scamchecker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Anti-Phishing, Dutch, and Belgian.


  Scamchecker''s developer surface includes support and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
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
  name: Scamchecker Domain Security
  slug: scamchecker-nl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scamchecker-nl
tags:
- Security
- Anti-Phishing
- Dutch
- Belgian
website: https://scamchecker.nl/
---
