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
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract exposing legal search and retrieval tools via JSON-RPC.
  name: AI Rechtshulp MCP
  slug: ai-rechtshulp-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ai-rechtshulp-nl/mcp/ai-rechtshulp-nl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai-rechtshulp-nl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ai-rechtshulp-nl/well-known/ai-rechtshulp-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-rechtshulp-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-rechtshulp-nl/hosts/ai-rechtshulp-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-rechtshulp-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-rechtshulp-nl/vendors/ai-rechtshulp-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-rechtshulp-nl-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-rechtshulp.nl/privacy/
- group: company
  title: ''
  type: Blog
  url: https://ai-rechtshulp.nl/blog/
- group: auth
  href: https://artifacts.apis.io/ai-rechtshulp-nl/security/ai-rechtshulp-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-rechtshulp-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-rechtshulp.nl/
- group: other
  href: https://artifacts.apis.io/ai-rechtshulp-nl/privacy/ai-rechtshulp-nl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-rechtshulp-nl-privacy-policy.yml
created: '2026-11-01'
description: AI Rechtshulp is een Nederlandse juridische AI-tool die gebruikers in staat stelt om Nederlandse en Europese rechtspraak te doorzoeken. Stel je vraag in gewone taal en krijg een onderbouwd antwoord met relevante uitspraken en wetsartikelen. De collectie groeit dagelijks met nieuwe publicaties, waardoor gebruikers steeds up-to-date informatie ontvangen.
image: https://ai-rechtshulp.nl/wp-content/uploads/2026/05/air-hero-ai-rechtshulp.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.ai-rechtshulp.nl.
  name: AI Rechtshulp MCP Server
  slug: ai-rechtshulp-nl-mcp-yml
modified: '2026-11-01'
name: AI Rechtshulp
nav: Providers
network: true
overview: 'AI Rechtshulp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Netherlands, Law, and Search.


  AI Rechtshulp''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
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
  previous_composite: 9.2
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ai-rechtshulp-nl/ai-rechtshulp-nl-2026-12-08T092018.png
security:
- kind: domain-security
  name: AI Rechtshulp Domain Security
  slug: ai-rechtshulp-nl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ai-rechtshulp-nl
tags:
- Artificial Intelligence
- Legal Tech
- Netherlands
- Law
- Search
website: https://ai-rechtshulp.nl/
---
