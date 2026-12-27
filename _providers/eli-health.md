---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_commerce: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/eli-health/plans/eli-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eli-health-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/eli-health/llms/eli-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eli-health-llms.txt
- group: build
  href: https://artifacts.apis.io/eli-health/mcp/eli-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eli-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eli-health/mcp/eli-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eli-health-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eli-health/well-known/eli-health-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eli-health-help-security.txt
- group: agent
  href: https://artifacts.apis.io/eli-health/well-known/eli-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eli-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/eli-health/hosts/eli-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eli-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/eli-health/integrations/eli-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eli-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eli-health/vendors/eli-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eli-health-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.eli.health/
- group: auth
  href: https://artifacts.apis.io/eli-health/security/eli-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eli-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eli.health/
- group: operate
  title: ''
  type: Support
  url: https://help.eli.health/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.eli.health/en/collections/14600621-getting-started
- group: company
  title: ''
  type: Blog
  url: https://eli.health/blogs/resources
- group: company
  title: ''
  type: Newsroom
  url: https://eli.health/blogs/press
- group: company
  title: ''
  type: About
  url: https://eli.health/pages/about
- group: operate
  title: ''
  type: Contact
  url: https://eli.health/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.eli.health/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eli.health/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eli.health/pages/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elihealth/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/myelihealth/
created: '2026-12-15'
description: Eli Health (legal entity Eli Science Inc., based in Montreal) makes the Hormometer, an instant at-home hormone testing system that measures cortisol, progesterone and testosterone from saliva and delivers results in about 20 minutes through the Eli mobile app. The company sells its tests direct to consumers and offers programs for organizations; it is backed by Techstars. No public developer API, documentation or developer portal is published on its website or help center.
image: https://eli.health/cdn/shop/files/generic-shopifypreview.png?v=1783544802&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at eli.health requiring OAuth; 14 tools listed.
  name: Eli Health storefront MCP (Shopify Universal Commerce Protocol)
  slug: eli-health-storefront-mcp-shopify-universal-commerce-protocol
modified: '2026-12-15'
name: Eli Health
nav: Providers
network: true
overview: 'Eli Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Women''s Health, Hormone Testing, and Diagnostics.


  Eli Health''s developer surface includes documentation, support, getting-started guide, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Eli Health Plans Pricing
  plan_count: 14
  slug: eli-health-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Eli Health Rate Limits
  slug: eli-health-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    base: 24.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 70.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eli Health Domain Security
  slug: eli-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eli-health
tags:
- Company
- Health
- Women's Health
- Hormone Testing
- Diagnostics
- Consumer Health
- Mobile App
website: https://eli.health/
---
