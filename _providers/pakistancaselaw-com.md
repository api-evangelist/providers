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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pakistancaselaw-com/llms/pakistancaselaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pakistancaselaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pakistancaselaw-com/mcp/pakistancaselaw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pakistancaselaw-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pakistancaselaw-com/hosts/pakistancaselaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pakistancaselaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pakistancaselaw-com/vendors/pakistancaselaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pakistancaselaw-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pakistancaselaw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pakistancaselaw.com/privacy
- group: auth
  href: https://artifacts.apis.io/pakistancaselaw-com/security/pakistancaselaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pakistancaselaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pakistancaselaw.com/
coverage:
  checked: '2026-11-20'
  detail: The site provides free legal judgments without any software product or developer API.
  evidence:
  - status: 200
    url: https://pakistancaselaw.com/
  reason: not-a-software-company
  state: none
created: '2026-11-20'
description: Pakistan Case Law provides a free online library of over 229,875 reported judgments from Pakistan’s courts dating from 1970 to the present. Users can search, read, print, and share full judgments without any account or fee. The service aims to make legal information accessible for researchers, lawyers, and the public, offering comprehensive coverage of Supreme Court, Federal Constitutional Court, Federal Shariat Court, and various high courts decisions.
image: https://pakistancaselaw.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at pakistancaselaw.com.
  name: Pakistan Case Law MCP Server
  slug: pakistancaselaw-com-mcp-yml
modified: '2026-11-20'
name: Pakistan Case Law
nav: Providers
network: true
overview: Pakistan Case Law is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Law, Legal Tech, Open Data, Pakistan, and Free.
random_paper: 39
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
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
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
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
  name: Pakistan Case Law Domain Security
  slug: pakistancaselaw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pakistancaselaw-com
tags:
- Law
- Legal Tech
- Open Data
- Pakistan
- Free
website: https://pakistancaselaw.com/
---
