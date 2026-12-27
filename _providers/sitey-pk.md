---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sitey provides website building services for small businesses in Pakistan, with bilingual pages and WhatsApp ordering.
  name: Sitey
  slug: sitey
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sitey-pk/plans/sitey-pk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitey-pk-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sitey-pk/security/sitey-pk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sitey-pk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sitey-pk/llms/sitey-pk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitey-pk-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitey-pk/mcp/sitey-pk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sitey-pk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sitey-pk/well-known/sitey-pk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitey-pk-security.txt
- group: agent
  href: https://artifacts.apis.io/sitey-pk/well-known/sitey-pk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitey-pk-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitey-pk/hosts/sitey-pk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitey-pk-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitey-pk/vendors/sitey-pk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitey-pk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitey.pk/terms/
- group: operate
  title: ''
  type: Support
  url: https://app.sitey.pk/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitey.pk/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://sitey.pk/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://sitey.pk/media/
- group: docs
  title: ''
  type: Documentation
  url: https://sitey.pk/guides/
- group: company
  title: ''
  type: Blog
  url: https://app.sitey.pk/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://sitey.pk/services/google-business-profile/
- group: auth
  href: https://artifacts.apis.io/sitey-pk/security/sitey-pk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitey-pk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitey-pk/security/sitey-pk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitey-pk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitey.pk/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.sitey.pk/openapi.json
  - status: 403
    url: https://api.sitey.pk/openapi.yaml
  - status: 404
    url: https://api.sitey.pk/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sitey is a two‑person web studio based in Islamabad, Pakistan, offering a free Urdu AI chat app and a suite of 67 free tools for creating ID cards, wedding invitations, posters, and business websites. It provides website design services, restaurant menu sites, Google Business Profile setup, and custom digital work, all in Urdu and English. The platform also includes AI‑powered voice notes, photo AI, and PDF utilities, targeting small businesses and individuals seeking affordable online solutions.
image: https://sitey.pk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.sitey.pk.
  name: Sitey MCP Server
  slug: sitey-pk-mcp-yml
modified: '2026-11-25'
name: Sitey
nav: Providers
network: true
overview: 'Sitey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WebStudio, Urdu, Artificial Intelligence, and Pakistan.


  Sitey''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Sitey Plans Pricing
  plan_count: 16
  slug: sitey-pk-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 24.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 70.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sitey Domain Security
  slug: sitey-pk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sitey Vulnerability Disclosure
  slug: sitey-pk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sitey-pk
tags:
- WebStudio
- Urdu
- Artificial Intelligence
- Pakistan
website: https://sitey.pk/
---
