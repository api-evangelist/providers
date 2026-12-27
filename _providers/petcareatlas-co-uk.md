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
    agent_skills: documented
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only Model Context Protocol (MCP) API providing access to veterinary practice data.
  name: PetCare Atlas MCP API
  slug: petcare-atlas-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/petcareatlas-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/petcareatlas-co-uk/llms/petcareatlas-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petcareatlas-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/petcareatlas-co-uk/mcp/petcareatlas-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/petcareatlas-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/petcareatlas-co-uk/hosts/petcareatlas-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/petcareatlas-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/petcareatlas-co-uk/vendors/petcareatlas-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/petcareatlas-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petcareatlas-co-uk/security/petcareatlas-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petcareatlas-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petcareatlas.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://petcareatlas.co.uk/developers
- group: docs
  title: ''
  type: Documentation
  url: https://petcareatlas.co.uk/developers
- group: docs
  title: ''
  type: APIReference
  url: https://petcareatlas.co.uk/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petcareatlas.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petcareatlas.co.uk/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://petcareatlas.co.uk/prices
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are HTML rendered by JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://petcareatlas.co.uk/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PetCare Atlas is a UK‑based platform that aggregates and maps veterinary practices, specialist clinics, and allied pet‑care providers across the United Kingdom. Users can search for vets, specialists, therapists, and related services, view pricing information for procedures, and access detailed care journeys. The service operates a free, read‑only Model Context Protocol (MCP) API that allows developers to programmatically retrieve provider data without authentication. Operated by Concierge Vet Ltd, the site aims to simplify pet‑care decisions for owners and professionals alike.
image: https://petcareatlas.co.uk/opengraph-image.png?fab718d6726b1722
layout: provider
mcp_servers:
- description: Remote MCP server at petcareatlas.co.uk.
  name: PetCare Atlas MCP Server
  slug: petcareatlas-co-uk-mcp-yml
modified: '2026-11-20'
name: PetCare Atlas
nav: Providers
network: true
overview: 'PetCare Atlas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Pet Care, United Kingdom, and Healthcare.


  PetCare Atlas'' developer surface includes documentation, API reference, pricing, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 28.4
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PetCare Atlas Domain Security
  slug: petcareatlas-co-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petcareatlas-co-uk
tags:
- Company
- Veterinary
- Pet Care
- United Kingdom
- Healthcare
website: https://petcareatlas.co.uk/
---
