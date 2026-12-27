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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/projectthunder-com/llms/projectthunder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectthunder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/projectthunder-com/mcp/projectthunder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/projectthunder-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/projectthunder-com/hosts/projectthunder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/projectthunder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/projectthunder-com/vendors/projectthunder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/projectthunder-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.projectthunder.com/status
- group: auth
  href: https://artifacts.apis.io/projectthunder-com/security/projectthunder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectthunder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectthunder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.projectthunder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.projectthunder.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.projectthunder.com/scan.html
- group: operate
  title: ''
  type: Support
  url: https://www.projectthunder.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.projectthunder.com/insights/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.projectthunder.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.projectthunder.com/privacy.html
coverage:
  checked: '2026-11-21'
  detail: The provider's website offers no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://projectthunder.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: ProjectThunder is a senior B2B e‑commerce and software studio founded in 2004. Based in Palm Desert, CA, they build digital solutions including custom software, ERP integrations, AI‑driven tools, and storefronts for manufacturers and distributors. Their portfolio spans BigCommerce, Microsoft Dynamics, SAP, and AI agentic systems, serving clients worldwide with a focus on senior engineering talent and long‑term relationships.
image: https://www.projectthunder.com/assets/img/social/og-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.projectthunder.com.
  name: ProjectThunder MCP Server
  slug: projectthunder-com-mcp-yml
modified: '2026-11-21'
name: ProjectThunder
nav: Providers
network: true
overview: 'ProjectThunder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, E-Commerce, Software, Artificial Intelligence, and ERP.


  ProjectThunder''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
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
    developer_ergonomics: 34.9
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProjectThunder Domain Security
  slug: projectthunder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: projectthunder-com
tags:
- B2B
- E-Commerce
- Software
- Artificial Intelligence
- ERP
website: https://projectthunder.com/
---
