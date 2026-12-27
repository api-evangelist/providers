---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    mcp_registry_listing: listed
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RenterCheck provides property check endpoints documented at the Guides page.
  name: RenterCheck API
  slug: rentercheck-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/rentercheck-co-uk/plans/rentercheck-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentercheck-co-uk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rentercheck-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rentercheck-co-uk/llms/rentercheck-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentercheck-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/rentercheck-co-uk/mcp/rentercheck-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rentercheck-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rentercheck-co-uk/mcp/rentercheck-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rentercheck-co-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/rentercheck-co-uk/hosts/rentercheck-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentercheck-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentercheck-co-uk/vendors/rentercheck-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentercheck-co-uk-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rentercheck.co.uk/guides
- group: auth
  href: https://artifacts.apis.io/rentercheck-co-uk/security/rentercheck-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentercheck-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentercheck.co.uk/
- group: company
  title: ''
  type: About
  url: https://rentercheck.co.uk/about
- group: commercial
  title: ''
  type: Pricing
  url: https://rentercheck.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rentercheck.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rentercheck.co.uk/privacy
coverage:
  checked: '2026-11-23'
  detail: The provider's documentation is served as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://rentercheck.co.uk/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RenterCheck provides free and paid property checks for renters in England, aggregating official public datasets such as EPC ratings, flood risk, crime rates, and tenancy agreement verification. Users can obtain a basic free property check, a £4.99 tenancy agreement check, or a complete report for £9.99, helping them make informed renting decisions without needing an account.
image: https://rentercheck.co.uk/opengraph-image.png?244f53b189f6756a
layout: provider
mcp_servers:
- description: Remote MCP server at rentercheck.co-uk.
  name: RenterCheck MCP Server
  slug: rentercheck-co-uk-mcp-yml
modified: '2026-11-23'
name: RenterCheck
nav: Providers
network: true
overview: 'RenterCheck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property, Rent, United Kingdom, and Tenancy.


  RenterCheck''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: RenterCheck Plans Pricing
  plan_count: 6
  slug: rentercheck-co-uk-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.0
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
  previous_composite: 18.3
  provenance:
    mcp: derived
    skills: derived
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
  name: RenterCheck Domain Security
  slug: rentercheck-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: area-check
  slug: rentercheck-co-uk-area-check
  url: https://artifacts.apis.io/rentercheck-co-uk/skills/rentercheck-co-uk-area-check.md
slug: rentercheck-co-uk
tags:
- Company
- Property
- Rent
- United Kingdom
- Tenancy
website: https://rentercheck.co.uk/
---
