---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server for ArtifactDeploy, enabling Claude AI to deploy artifacts via the MCP endpoint.
  name: ArtifactDeploy MCP
  slug: artifactdeploy-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/artifactdeploy-com/mcp/artifactdeploy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artifactdeploy-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/artifactdeploy-com/well-known/artifactdeploy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artifactdeploy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/artifactdeploy-com/hosts/artifactdeploy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artifactdeploy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/artifactdeploy-com/vendors/artifactdeploy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artifactdeploy-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://artifactdeploy.com/press
- group: start
  title: ''
  type: Login
  url: https://artifactdeploy.com/auth/signin
- group: auth
  href: https://artifacts.apis.io/artifactdeploy-com/security/artifactdeploy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artifactdeploy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artifactdeploy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://artifactdeploy.com/docs
- group: company
  title: ''
  type: Blog
  url: https://artifactdeploy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://artifactdeploy.com/pricing
- group: company
  title: ''
  type: About
  url: https://artifactdeploy.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artifactdeploy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artifactdeploy.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://artifactdeploy.com/contact
- group: commercial
  href: https://artifacts.apis.io/artifactdeploy-com/terms/artifactdeploy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artifactdeploy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artifactdeploy-com/privacy/artifactdeploy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artifactdeploy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artifactdeploy-com/eligibility/artifactdeploy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artifactdeploy-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/artifactdeploy-com/data-license/artifactdeploy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artifactdeploy-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation is publicly readable but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://artifactdeploy.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ArtifactDeploy is a platform that enables Claude AI users to instantly publish generated artifacts—such as web pages, dashboards, slide decks, markdown docs, and full‑site prototypes—to permanent, shareable URLs. It provides rich link previews on WhatsApp, LinkedIn, and other social channels, personal link analytics showing who opened each link and when, and a suite of templates and tools for freelancers, creators, small businesses, and teams. The service offers a free tier with no credit‑card required and paid plans with higher limits, custom domain support, and team collaboration features.
image: https://artifactdeploy.com/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.artifactdeploy.com.
  name: ArtifactDeploy MCP Server
  slug: artifactdeploy-com-mcp-yml
modified: '2026-11-01'
name: ArtifactDeploy
nav: Providers
network: true
overview: 'ArtifactDeploy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, Deployment, Templates, and Collaboration.


  ArtifactDeploy''s developer surface includes documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: ArtifactDeploy Plans Pricing
  plan_count: 0
  slug: artifactdeploy-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ArtifactDeploy Rate Limits
  slug: artifactdeploy-com-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.74
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artifactdeploy-com/artifactdeploy-com-2026-12-08T192858.png
security:
- kind: authentication
  name: ArtifactDeploy Authentication
  slug: artifactdeploy-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ArtifactDeploy Domain Security
  slug: artifactdeploy-com-domain-security
  summary_line: TLSv1.3
slug: artifactdeploy-com
tags:
- Artificial Intelligence
- No-Code
- Deployment
- Templates
- Collaboration
website: https://artifactdeploy.com/
---
