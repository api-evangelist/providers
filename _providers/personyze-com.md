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
- description: Personyze provides a REST API for website personalization, recommendations, and analytics. Documentation is available at the developer portal but no machine‑readable OpenAPI spec was found.
  name: Personyze API
  slug: personyze-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/personyze-com/llms/personyze-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/personyze-com-llms.txt
- group: build
  href: https://artifacts.apis.io/personyze-com/mcp/personyze-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/personyze-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/personyze-com/mcp/personyze-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/personyze-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/personyze-com/well-known/personyze-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/personyze-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/personyze-com/well-known/personyze-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/personyze-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/personyze-com/hosts/personyze-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/personyze-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/personyze-com/vendors/personyze-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/personyze-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/personyze-com/packages/personyze-com-packages.yml
  title: ''
  type: SDKs
  url: packages/personyze-com-packages.yml
- group: build
  href: https://artifacts.apis.io/personyze-com/packages/personyze-com-packages.yml
  title: ''
  type: Packages
  url: packages/personyze-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.personyze.com/apps/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.personyze.com/security/
- group: start
  title: ''
  type: Login
  url: https://personyze.com/panel2/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.personyze.com/apps/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.personyze.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.personyze.com/personyze-technical-setup-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/personyze
- group: auth
  href: https://artifacts.apis.io/personyze-com/security/personyze-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/personyze-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://personyze.com/
coverage:
  checked: '2026-11-20'
  detail: Developer portal provides documentation but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://www.personyze.com/apps/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Personyze provides an AI-driven website personalization platform that offers product and content recommendations, dynamic landing pages, A/B testing, email, push and SMS personalization, as well as analytics and GDPR‑compliant data handling. Their solution serves e‑commerce, SaaS, B2B, publishing and travel sites, helping businesses increase conversion rates and customer engagement through behavioral targeting and AI tools.
image: https://content.personyze.com/wp-content/uploads/og-31903-home-2310.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at personyze.com requiring OAuth.
  name: Personyze MCP Server
  slug: personyze-com-mcp-yml
modified: '2026-11-20'
name: Personyze
nav: Providers
network: true
overview: 'Personyze is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personalization, Recommendations, A/B Testing, Email Marketing, and Push Notifications.


  Personyze''s developer surface includes engineering blog, getting-started guide, and 16 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Personyze Domain Security
  slug: personyze-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: personyze-com
tags:
- Personalization
- Recommendations
- A/B Testing
- Email Marketing
- Push Notifications
- SMS Marketing
- Analytics
- Artificial Intelligence
website: https://personyze.com/
---
