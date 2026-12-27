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
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace API for enrichment programs, as documented on the developer portal.
  name: Enrichment Kids API
  slug: enrichment-kids-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/enrichment-kids/changelog/enrichment-kids-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enrichment-kids-changelog.yml
- group: agent
  href: https://artifacts.apis.io/enrichment-kids/llms/enrichment-kids-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enrichment-kids-llms.txt
- group: agent
  href: https://artifacts.apis.io/enrichment-kids/mcp/enrichment-kids-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enrichment-kids-mcp.yml
- group: other
  href: https://artifacts.apis.io/enrichment-kids/hosts/enrichment-kids-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enrichment-kids-hosts.yml
- group: other
  href: https://artifacts.apis.io/enrichment-kids/vendors/enrichment-kids-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enrichment-kids-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://enrichment.kids/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://dev.enrichment.kids/
- group: auth
  href: https://artifacts.apis.io/enrichment-kids/security/enrichment-kids-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrichment-kids-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enrichment.kids/
- group: company
  title: ''
  type: Blog
  url: https://enrichment.kids/blog
- group: company
  title: ''
  type: About
  url: https://enrichment.kids/about
- group: operate
  title: ''
  type: Support
  url: https://support.enrichment.kids/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.enrichment.kids/portal/en/kb/articles/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.enrichment.kids/portal/en/kb/articles/terms-of-service
created: '2026-11-06'
description: Enrichment.kids is an independently owned, family‑run platform based in Petaluma, CA, connecting parents with local enrichment programs for children. Founded by parents Dave and Jessie, the service grew from their own kids’ needs into a marketplace for ballet schools, Montessori programs, gymnastics studios, nature preschools, and community centers across the Bay Area and beyond. It offers a searchable catalog of sports, arts, STEM, and outdoor activities, helping families discover and book classes, camps, and drop‑in sessions.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.enrichment.kids.
  name: Enrichment.kids MCP Server
  slug: enrichment-kids-mcp-yml
modified: '2026-11-06'
name: Enrichment.kids
nav: Providers
network: true
overview: 'Enrichment.kids is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Kids, Marketplace, Activities, and Family Run.


  Enrichment.kids'' developer surface includes changelog, documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: Enrichment.kids Domain Security
  slug: enrichment-kids-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enrichment-kids
tags:
- Education
- Kids
- Marketplace
- Activities
- Family Run
- Company
website: https://enrichment.kids/
---
