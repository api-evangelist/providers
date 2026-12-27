---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
- description: Remote Streamable HTTP MCP server advertised in cnregwatch.com/llms.txt as the "China data MCP". It exposes five free tools (list_capabilities, get_pricing, sample_eligibility, check_visa_free_eligibi
  name: CN RegWatch China Data MCP
  slug: china-data-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/cnregwatch-com/rate-limits/cnregwatch-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnregwatch-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnregwatch-com/plans/cnregwatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnregwatch-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cnregwatch-com/changelog/cnregwatch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cnregwatch-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cnregwatch-com/authentication/cnregwatch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnregwatch-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cnregwatch-com/llms/cnregwatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cnregwatch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cnregwatch-com/mcp/cnregwatch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnregwatch-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cnregwatch-com/hosts/cnregwatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnregwatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cnregwatch-com/vendors/cnregwatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnregwatch-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cnregwatch-com/security/cnregwatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnregwatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnregwatch.com/
- group: company
  title: ''
  type: About
  url: https://cnregwatch.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://cnregwatch.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://cnregwatch.com/changelog/
- group: operate
  title: ''
  type: Support
  url: https://cnregwatch.com/contact/
- group: other
  title: ''
  type: RSSFeed
  url: https://cnregwatch.com/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cnregwatch.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnregwatch.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/cnregwatch-com/terms/cnregwatch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnregwatch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnregwatch-com/privacy/cnregwatch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnregwatch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnregwatch-com/eligibility/cnregwatch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnregwatch-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cnregwatch-com/data-license/cnregwatch-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cnregwatch-com-data-license.yml
created: '2026-11-04'
description: CN RegWatch is a China regulation monitoring service for foreign businesses, operated by INTELLIFIN LIMITED. It watches official Chinese government sources (the State Council's English latest policy releases and MOFCOM policy releases) and sends short English email alerts with a link to the original document, filterable by topic such as foreign investment, IP, compliance, environment and mobility. It offers a free weekly digest and public sample/RSS feed, paid Pro and Team plans, and a remote 'China data MCP' server at https://cnregwatch.com/mcp with tools for visa-free eligibility and the latest regulation changes. It is not legal advice.
image: https://cnregwatch.com/favicon.svg
layout: provider
mcp_servers:
- description: Official remote Streamable HTTP MCP server advertised in https://cnregwatch.com/llms.txt as the "China data MCP". Live initialize and tools/list (JSON-RPC POST, no credentials) returned server cnregwa
  name: CN RegWatch China Data MCP
  slug: cn-regwatch-china-data-mcp
modified: '2026-11-04'
name: CN RegWatch
nav: Providers
network: true
overview: 'CN RegWatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, China, Regulatory Compliance, Regulation Monitoring, and Government Policy.


  CN RegWatch''s developer surface includes changelog, authentication, pricing, support, and 17 more developer resources.'
plans:
- name: CN RegWatch Plans Pricing
  plan_count: 4
  slug: cnregwatch-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: CN RegWatch Rate Limits
  slug: cnregwatch-com-rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CN RegWatch Authentication
  slug: cnregwatch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CN RegWatch Domain Security
  slug: cnregwatch-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cnregwatch-com
tags:
- Company
- China
- Regulatory Compliance
- Regulation Monitoring
- Government Policy
- Foreign Investment
- Alerts
- MCP
website: https://cnregwatch.com/
---
