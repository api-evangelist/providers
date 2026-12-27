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
    agentic_commerce: platform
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
    mcp_server: platform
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/beamtlc-com/llms/beamtlc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beamtlc-com-llms.txt
- group: build
  href: https://artifacts.apis.io/beamtlc-com/mcp/beamtlc-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/beamtlc-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/beamtlc-com/mcp/beamtlc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beamtlc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beamtlc-com/well-known/beamtlc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beamtlc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/beamtlc-com/hosts/beamtlc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beamtlc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/beamtlc-com/vendors/beamtlc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beamtlc-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopbeam.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopbeam.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://shopbeam.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/beamtlc-com/security/beamtlc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamtlc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beamtlc.com
- group: company
  title: ''
  type: About
  url: https://shopbeam.com/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://shopbeam.com/blogs/all
- group: operate
  title: ''
  type: Support
  url: https://shopbeam.com/pages/support
- group: commercial
  href: https://artifacts.apis.io/beamtlc-com/terms/beamtlc-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beamtlc-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beamtlc-com/privacy/beamtlc-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beamtlc-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beamtlc-com/eligibility/beamtlc-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beamtlc-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beamtlc-com/ai-preferences/beamtlc-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beamtlc-com-ai-preferences.yml
coverage:
  checked: '2026-10-23'
  detail: The provider’s website is a Shopify storefront that renders documentation via JavaScript and provides no machine‑readable API specification.
  evidence:
  - status: 301
    url: https://shopbeam.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Beam is a wellness-focused consumer brand offering science-backed nutritional supplements and health products. Through its online storefront shopbeam.com, Beam provides a range of items such as sleep aids, gut health powders, women's health supplements, and fitness nutrition. The company emphasizes evidence-based formulations and aims to improve everyday health and performance for a broad audience.
layout: provider
mcp_servers:
- description: Remote MCP server at beamtlc.myshopify.com.
  name: Beam MCP Server
  slug: beamtlc-com-mcp-yml
modified: '2026-10-22'
name: Beam
nav: Providers
network: true
overview: 'Beam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Supplements, Health, and E-Commerce.


  Beam''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beamtlc-com/beamtlc-com-2026-11-03T121638.png
security:
- kind: domain-security
  name: Beam Domain Security
  slug: beamtlc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beamtlc-com
tags:
- Company
- Wellness
- Supplements
- Health
- E-Commerce
website: https://beamtlc.com
---
