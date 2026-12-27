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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Rechnungslotse invoicing service, documented at the product page.
  name: Rechnungslotse API
  slug: rechnungslotse-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rechnungslotse-de/llms/rechnungslotse-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rechnungslotse-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/rechnungslotse-de/mcp/rechnungslotse-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rechnungslotse-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rechnungslotse-de/well-known/rechnungslotse-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rechnungslotse-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/rechnungslotse-de/hosts/rechnungslotse-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rechnungslotse-de-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://rechnungslotse.de/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rechnungslotse.de/datenschutz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rechnungslotse
- group: auth
  href: https://artifacts.apis.io/rechnungslotse-de/security/rechnungslotse-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rechnungslotse-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rechnungslotse.de/
- group: start
  title: ''
  type: GettingStarted
  url: https://rechnungslotse.de/produkt
- group: commercial
  title: ''
  type: Pricing
  url: https://rechnungslotse.de/preise
- group: company
  title: ''
  type: Blog
  url: https://rechnungslotse.de/blog
- group: operate
  title: ''
  type: Contact
  url: mailto:kontakt@rechnungslotse.de
created: '2026-11-22'
description: Rechnungslotse is a German web service that guides users step‑by‑step through creating compliant electronic invoices (XRechnung and ZUGFeRD). It offers a no‑account, four‑step process, validates the invoice before download, and provides support via email. The platform targets businesses needing legally valid e‑invoices in Germany.
image: https://rechnungslotse.de/opengraph-image?9397ff161c708dbb
layout: provider
mcp_servers:
- description: Remote MCP server at rechnungslotse.de.
  name: Rechnungslotse MCP Server
  slug: rechnungslotse-de-mcp-yml
modified: '2026-11-22'
name: Rechnungslotse
nav: Providers
network: true
overview: 'Rechnungslotse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Invoicing, Germany, and Software-as-a-Service.


  Rechnungslotse''s developer surface includes support, getting-started guide, pricing, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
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
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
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
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rechnungslotse Domain Security
  slug: rechnungslotse-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rechnungslotse-de
tags:
- Finance
- Invoicing
- Germany
- Software-as-a-Service
website: https://rechnungslotse.de/
---
