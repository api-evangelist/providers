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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/briefverzenden-nl/llms/briefverzenden-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/briefverzenden-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/briefverzenden-nl/mcp/briefverzenden-nl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/briefverzenden-nl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/briefverzenden-nl/well-known/briefverzenden-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/briefverzenden-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/briefverzenden-nl/hosts/briefverzenden-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/briefverzenden-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/briefverzenden-nl/vendors/briefverzenden-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/briefverzenden-nl-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.briefverzenden.nl/en/registered-email
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.briefverzenden.nl/privacy
- group: auth
  href: https://artifacts.apis.io/briefverzenden-nl/security/briefverzenden-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briefverzenden-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://briefverzenden.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://www.briefverzenden.nl/agents
- group: company
  title: ''
  type: About
  url: https://www.briefverzenden.nl/over-ons
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.briefverzenden.nl/voorwaarden
- group: commercial
  href: https://artifacts.apis.io/briefverzenden-nl/terms/briefverzenden-nl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/briefverzenden-nl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/briefverzenden-nl/privacy/briefverzenden-nl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/briefverzenden-nl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/briefverzenden-nl/eligibility/briefverzenden-nl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/briefverzenden-nl-eligibility.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite a documented API reference page.
  evidence:
  - status: 200
    url: https://www.briefverzenden.nl/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Briefverzenden biedt een online service waarmee je in ongeveer 30 seconden een brief kunt versturen zonder printer. Je uploadt eenvoudig een PDF, wij printen en verzenden de brief binnen 24 uur. De service omvat ook aangetekende verzending, zonder dat je een postzegel of een account nodig hebt. Het platform richt zich op snelle, papierloze postverzending voor zowel particulieren als bedrijven, met een gebruiksvriendelijke interface en transparante prijzen.
layout: provider
mcp_servers:
- description: Remote MCP server at www.briefverzenden.nl.
  name: Briefverzenden MCP Server
  slug: briefverzenden-nl-mcp-yml
modified: '2026-11-03'
name: Briefverzenden
nav: Providers
network: true
overview: 'Briefverzenden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Online, Postal, PDF, and Netherlands.


  Briefverzenden''s developer surface includes signup flow, documentation, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.0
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
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Briefverzenden Domain Security
  slug: briefverzenden-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: briefverzenden-nl
tags:
- Company
- Online
- Postal
- PDF
- Netherlands
website: https://briefverzenden.nl/
---
