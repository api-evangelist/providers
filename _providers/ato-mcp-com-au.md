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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Australian Tax MCP providing AI agent tools over ATO documents.
  name: Australian Tax MCP API
  slug: australian-tax-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ato-mcp-com-au/plans/ato-mcp-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ato-mcp-com-au-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ato-mcp-com-au/changelog/ato-mcp-com-au-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ato-mcp-com-au-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/william-laverty/ato-mcp/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/ato-mcp-com-au/llms/ato-mcp-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ato-mcp-com-au-llms.txt
- group: auth
  href: https://artifacts.apis.io/ato-mcp-com-au/well-known/ato-mcp-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ato-mcp-com-au-security.txt
- group: agent
  href: https://artifacts.apis.io/ato-mcp-com-au/well-known/ato-mcp-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ato-mcp-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/ato-mcp-com-au/hosts/ato-mcp-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ato-mcp-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/ato-mcp-com-au/vendors/ato-mcp-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ato-mcp-com-au-vendors.yml
- group: build
  href: https://artifacts.apis.io/ato-mcp-com-au/packages/ato-mcp-com-au-packages.yml
  title: ''
  type: SDKs
  url: packages/ato-mcp-com-au-packages.yml
- group: build
  href: https://artifacts.apis.io/ato-mcp-com-au/packages/ato-mcp-com-au-packages.yml
  title: ''
  type: Packages
  url: packages/ato-mcp-com-au-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ato-mcp.com.au/terms
- group: auth
  href: https://artifacts.apis.io/ato-mcp-com-au/security/ato-mcp-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ato-mcp-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ato-mcp-com-au/security/ato-mcp-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ato-mcp-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ato-mcp.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://ato-mcp.com.au/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ato-mcp.com.au/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://ato-mcp.com.au/install
- group: company
  title: ''
  type: Blog
  url: https://ato-mcp.com.au/feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ato-mcp.com.au/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ato-mcp.com.au/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/william-laverty/ato-mcp
- group: commercial
  href: https://artifacts.apis.io/ato-mcp-com-au/terms/ato-mcp-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ato-mcp-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ato-mcp-com-au/privacy/ato-mcp-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ato-mcp-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ato-mcp-com-au/eligibility/ato-mcp-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ato-mcp-com-au-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ato-mcp-com-au/ai-preferences/ato-mcp-com-au-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ato-mcp-com-au-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: MCP endpoint requires POST JSON-RPC and returns 405 for GET, blocking contract discovery.
  evidence:
  - status: 405
    url: https://api.ato-mcp.com.au/mcp
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Australian Tax MCP is an independent project providing AI agents with cited retrieval over 34,500 ATO documents, the Income Tax and GST Acts, and 4,900 public rulings via the Model Context Protocol. Not affiliated with the Australian Taxation Office.
image: https://ato-mcp.com.au/logo-square.png
layout: provider
modified: '2026-11-01'
name: Australian Tax MCP
nav: Providers
network: true
overview: 'Australian Tax MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Artificial Intelligence, Australia, MCP, and Open Data.


  Australian Tax MCP''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Australian Tax MCP Plans Pricing
  plan_count: 3
  slug: ato-mcp-com-au-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 13.3
      score: 25.5
      weight: 0.15
    base: 31.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 33.7
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ato-mcp-com-au/ato-mcp-com-au-2026-12-08T193159.png
security:
- kind: domain-security
  name: Australian Tax MCP Domain Security
  slug: ato-mcp-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Australian Tax MCP Vulnerability Disclosure
  slug: ato-mcp-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ato-mcp-com-au
tags:
- Tax
- Artificial Intelligence
- Australia
- MCP
- Open Data
website: https://ato-mcp.com.au/
---
