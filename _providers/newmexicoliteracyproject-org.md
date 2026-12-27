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
    consent_identity: signal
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
  score: 5.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://newmexicoliteracyproject.org/cite.txt
- group: agent
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/llms/newmexicoliteracyproject-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newmexicoliteracyproject-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/mcp/newmexicoliteracyproject-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/newmexicoliteracyproject-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/well-known/newmexicoliteracyproject-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/newmexicoliteracyproject-org-security.txt
- group: agent
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/well-known/newmexicoliteracyproject-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newmexicoliteracyproject-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/hosts/newmexicoliteracyproject-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newmexicoliteracyproject-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/vendors/newmexicoliteracyproject-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newmexicoliteracyproject-org-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://newmexicoliteracyproject.org/first-edition/playground
- group: company
  title: ''
  type: Newsroom
  url: https://newmexicoliteracyproject.org/press
- group: auth
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/security/newmexicoliteracyproject-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/newmexicoliteracyproject-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/newmexicoliteracyproject-org/security/newmexicoliteracyproject-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newmexicoliteracyproject-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newmexicoliteracyproject.org/
- group: company
  title: ''
  type: Blog
  url: https://newmexicoliteracyproject.org/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newmexicoliteracyproject.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newmexicoliteracyproject.org/privacy
coverage:
  checked: '2026-11-19'
  detail: The New Mexico Literacy Project provides donation services and has no public API surface.
  evidence:
  - status: 200
    url: https://newmexicoliteracyproject.org/
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: The New Mexico Literacy Project (NMLP) is a locally owned nonprofit organization in Albuquerque that rescues, redistributes, and recycles books, media, clothing, and electronics. It offers free 24/7 drop boxes, book pickup services, clothing and e‑waste donation programs, and estate clean‑out assistance. NMLP serves the community by providing free resources, supporting families after a death, and preserving genealogical materials, while operating without tax‑deductible donation status.
image: https://newmexicoliteracyproject.org/images/nmlp-og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at newmexicoliteracyproject.org.
  name: New Mexico Literacy Project MCP Server
  slug: newmexicoliteracyproject-org-mcp-yml
modified: '2026-11-19'
name: New Mexico Literacy Project
nav: Providers
network: true
overview: 'New Mexico Literacy Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Literacy, Book Donation, Community Service, and Albuquerque.


  New Mexico Literacy Project''s developer surface includes sandbox, engineering blog, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 70.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - north-america
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New Mexico Literacy Project Domain Security
  slug: newmexicoliteracyproject-org-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: New Mexico Literacy Project Vulnerability Disclosure
  slug: newmexicoliteracyproject-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: newmexicoliteracyproject-org
tags:
- Non-Profit
- Literacy
- Book Donation
- Community Service
- Albuquerque
website: https://newmexicoliteracyproject.org/
---
