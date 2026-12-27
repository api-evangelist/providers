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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Teas.co.uk Agentic Access
  operation_count: 117
  slug: teas-co-uk-agentic-access
  summary_line: 117 operations · 2 acting
api_count: 1
apis:
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The anchor API from Teas.co.uk — 10 operation(s) for anchor.
  name: Teas.co.uk Anchor API
  slug: teas-co-uk-anchor-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The discovery API from Teas.co.uk — 35 operation(s) for discovery.
  name: Teas.co.uk Discovery API
  slug: teas-co-uk-discovery-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The mcp API from Teas.co.uk — 1 operation(s) for mcp.
  name: Teas.co.uk MCP API
  slug: teas-co-uk-mcp-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The media API from Teas.co.uk — 6 operation(s) for media.
  name: Teas.co.uk Media API
  slug: teas-co-uk-media-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The narrative API from Teas.co.uk — 13 operation(s) for narrative.
  name: Teas.co.uk Narrative API
  slug: teas-co-uk-narrative-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The sitemap API from Teas.co.uk — 6 operation(s) for sitemap.
  name: Teas.co.uk Sitemap API
  slug: teas-co-uk-sitemap-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The structured API from Teas.co.uk — 40 operation(s) for structured.
  name: Teas.co.uk Structured API
  slug: teas-co-uk-structured-api
- baseURL: https://teas.co.uk
  baseurl_source: declared
  description: The Under The Hood API from Teas.co.uk — 1 operation(s) for under the hood.
  name: Teas.co.uk Under The Hood API
  slug: teas-co-uk-under-the-hood-api
- description: 'The public WordPress REST API (wp-json) of the Teas.co.uk website at teas.co.uk: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Teas.co.uk Website (WordPress REST)
  slug: teas-co-uk-website-wordpress-rest
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/teas-co-uk/capabilities/teas-co-uk-capability-edges.yml
  title: Teas.co.uk Business Capability Map
  type: CapabilityMap
  url: capabilities/teas-co-uk-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://teas.co.uk/security/
- group: agent
  href: https://artifacts.apis.io/teas-co-uk/agentic-access/teas-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teas-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/teas-co-uk/rules/teas-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/teas-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/teas-co-uk/vocabulary/teas-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teas-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teas-co-uk/errors/teas-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teas-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teas-co-uk/conformance/teas-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teas-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teas-co-uk/llms/teas-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teas-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/teas-co-uk/a2a/teas-co-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/teas-co-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/teas-co-uk/mcp/teas-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teas-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/teas-co-uk/well-known/teas-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teas-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/teas-co-uk/well-known/teas-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teas-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/teas-co-uk/hosts/teas-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teas-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/teas-co-uk/vendors/teas-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teas-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teas.co.uk/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://teas.co.uk/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teas.co.uk/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://teas.co.uk/news/
- group: auth
  href: https://artifacts.apis.io/teas-co-uk/security/teas-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teas-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teas-co-uk/security/teas-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teas-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teas.co.uk/
created: '2026-11-25'
description: Teas.co.uk is a specialist UK tea marketplace based in Tunbridge Wells, Kent. It offers a wide range of tea products including black, green, herbal, and specialty blends, with free UK delivery over £35. The site provides AI-powered shopping assistance, detailed product guides, and a rewards programme. It also publishes an OpenAPI specification for its AI and catalog services, and maintains developer resources such as llms.txt and well‑known endpoints.
image: https://teas.co.uk/wp-content/uploads/2026/01/teas-new-logos-4-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at teas.co.uk.
  name: Teas.co.uk MCP Server
  slug: teas-co-uk-mcp-yml
modified: '2026-11-25'
name: Teas.co.uk
nav: Providers
network: true
overview: 'Teas.co.uk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Anchor API, Discovery API, MCP API, and 6 more. Tagged areas include Tea, British Tea, Gift Cards, Rewards, and Recipes.


  The Teas.co.uk catalog on APIs.io includes 1 Spectral governance ruleset.


  Teas.co.uk''s developer surface includes support and 20 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Teas.co.uk API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: teas-co-uk-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 14.2
    developer_ergonomics: 14.0
    discoverability: 78.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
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
  previous_composite: 20.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Teas.co.uk Domain Security
  slug: teas-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Teas.co.uk Vulnerability Disclosure
  slug: teas-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teas-co-uk
tags:
- Tea
- British Tea
- Gift Cards
- Rewards
- Recipes
website: https://teas.co.uk/
---
