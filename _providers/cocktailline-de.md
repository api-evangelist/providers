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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, unauthenticated streamable-HTTP Model Context Protocol server listed in cocktailline.de/llms.txt as tools for AI agents (find cocktails by ingredients, fetch a recipe, list missing ingredients
  name: Cocktailline MCP Server
  slug: cocktailline-mcp-server
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/cocktailline-de/conventions/cocktailline-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cocktailline-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cocktailline-de/authentication/cocktailline-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cocktailline-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/cocktailline-de/conformance/cocktailline-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cocktailline-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cocktailline-de/llms/cocktailline-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cocktailline-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/cocktailline-de/mcp/cocktailline-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cocktailline-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cocktailline-de/well-known/cocktailline-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cocktailline-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/cocktailline-de/hosts/cocktailline-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocktailline-de-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.instagram.com/
- group: auth
  href: https://artifacts.apis.io/cocktailline-de/security/cocktailline-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocktailline-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocktailline.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocktailline.de/en/privacy
- group: other
  title: ''
  type: Imprint
  url: https://cocktailline.de/impressum
- group: commercial
  title: ''
  type: License
  url: https://cocktailline.de/license.xml
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cocktailline/
- group: other
  title: ''
  type: Pinterest
  url: https://www.pinterest.de/cocktailline/
- group: other
  href: https://artifacts.apis.io/cocktailline-de/privacy/cocktailline-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cocktailline-de-privacy-policy.yml
created: '2026-11-04'
description: Cocktailline (cocktailline.de) is a multilingual cocktail recipe site and ingredient finder run by Marco Scheel in Hamburg, Germany. Visitors enter the ingredients they have at home and get matching cocktail recipes, including drinks that are one ingredient short. Its llms.txt lists about 115 curated recipes in German, English, French and Spanish, plus non-alcoholic drinks and themed lists. It also runs a public, unauthenticated streamable-HTTP MCP server at https://cocktailline.de/mcp for AI agents, with tools for finding cocktails by ingredient, fetching recipes and listing missing ingredients. The site is funded by affiliate links.
image: https://cocktailline.de/icons/icon-512.png
layout: provider
mcp_servers:
- description: Official public MCP server operated by Cocktailline (cocktailline.de), advertised in its llms.txt and /.well-known/mcp.json. Anonymous initialize and tools/list on 2026-11-04 both returned HTTP 200; t
  name: Cocktailline MCP Server
  slug: cocktailline-mcp-server
modified: '2026-11-04'
name: Cocktailline
nav: Providers
network: true
overview: 'Cocktailline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cocktails, Recipes, Food and Beverage, and Ingredient Finder.


  Cocktailline''s developer surface includes authentication, documentation, and 14 more developer resources.'
plans:
- name: Cocktailline Plans Pricing
  plan_count: 0
  slug: cocktailline-de-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Cocktailline Rate Limits
  slug: cocktailline-de-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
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
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cocktailline Authentication
  slug: cocktailline-de-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Cocktailline Domain Security
  slug: cocktailline-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cocktailline-de
tags:
- Company
- Cocktails
- Recipes
- Food and Beverage
- Ingredient Finder
- MCP
- Germany
- Consumer
website: https://cocktailline.de/
---
