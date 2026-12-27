---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
- description: InkFE MCP provides AI connection management and other services via a JSON-RPC API.
  name: InkFE MCP
  slug: inkfe-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/inkfe-com/authentication/inkfe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inkfe-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/inkfe-com/llms/inkfe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkfe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/inkfe-com/well-known/inkfe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkfe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkfe-com/hosts/inkfe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkfe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkfe-com/vendors/inkfe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkfe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inkfe.com/tos
- group: operate
  title: ''
  type: Support
  url: https://www.inkfe.com/support/design-reuploads
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inkfe.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inkfe.com/mcp/docs
- group: docs
  title: ''
  type: Documentation
  url: https://dev.inkfe.com/
- group: auth
  href: https://artifacts.apis.io/inkfe-com/security/inkfe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkfe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkfe.com/
coverage:
  checked: '2026-11-12'
  detail: MCP endpoint requires JSON-RPC authentication, returning 401 on unauthenticated requests.
  evidence:
  - status: 401
    url: https://dev.inkfe.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-12'
description: InkFE is an online custom printing service offering business cards, flyers, postcards, posters, stickers, and labels across the United States. Customers can design their own products using templates or upload artwork, with premium printing and shipping options. The company focuses on fast turnaround, high-quality materials, and a user-friendly e‑commerce experience.
image: https://www.inkfe.com/assets/opengraph.jpg
layout: provider
modified: '2026-11-12'
name: InkFE
nav: Providers
network: true
overview: 'InkFE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, E-Commerce, Custom Design, Marketing Materials, and United States.


  InkFE''s developer surface includes authentication, support, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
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
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkfe-com/inkfe-com-2026-12-08T220657.png
security:
- kind: authentication
  name: InkFE Authentication
  slug: inkfe-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: InkFE Domain Security
  slug: inkfe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inkfe-com
tags:
- Printing
- E-Commerce
- Custom Design
- Marketing Materials
- United States
website: https://inkfe.com/
---
