---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (JSON-RPC 2.0 over streamable HTTP, no API key for the public tool surface) that lets AI agents search the Commonlands M12/C-mount lens catalog, match lenses to image sensors,
  name: Commonlands Optics MCP Server
  slug: commonlands-optics-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/commonlands-com/integrations/commonlands-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commonlands-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/commonlands-com/rate-limits/commonlands-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commonlands-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/commonlands-com/conventions/commonlands-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commonlands-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/commonlands-com/conventions/commonlands-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commonlands-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commonlands-com/authentication/commonlands-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commonlands-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/commonlands-com/lifecycle/commonlands-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commonlands-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commonlands-com/lifecycle/commonlands-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commonlands-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commonlands-com/conformance/commonlands-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commonlands-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commonlands-com/llms/commonlands-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonlands-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/commonlands-com/mcp/commonlands-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commonlands-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commonlands-com/well-known/commonlands-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commonlands-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commonlands-com/hosts/commonlands-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonlands-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/commonlands-com/vendors/commonlands-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonlands-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/commonlands-com/security/commonlands-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonlands-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonlands.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commonlands.com/pages/agentic-mcp-for-m12-lenses-and-optics
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CommonlandsAbbe
- group: company
  title: ''
  type: Blog
  url: https://commonlands.com/blogs/technical
- group: operate
  title: ''
  type: Support
  url: https://commonlands.com/pages/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://commonlands.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commonlands.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commonlands.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commonlands
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@commonlands
- group: commercial
  href: https://artifacts.apis.io/commonlands-com/terms/commonlands-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commonlands-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commonlands-com/privacy/commonlands-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commonlands-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commonlands-com/eligibility/commonlands-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commonlands-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/commonlands-com/data-license/commonlands-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commonlands-com-data-license.yml
created: '2026-11-04'
description: Commonlands Optics (Commonlands LLC) is a San Diego, CA precision optics company that designs, manufactures and sells M12 (S-mount), C-mount, CS-mount and M8/M7 lenses, optical filters and mounts for embedded machine vision, robotics, drones, IoT and automotive cameras, alongside free camera calculators, custom lens design, camera module assembly and MTF testing services. It publishes an llms.txt and a public MCP server (mcp.commonlands.com) letting AI agents query lens data, match sensors, compute field of view and hand off carts.
image: https://commonlands.com/cdn/shop/files/Commonlands_Camera_Logo_20230119_Blacks_fixed_horizontal_452px_h.jpg?v=1747380076
json_schemas:
- name: Commonlands Com Mcp Tools List
  property_count: 0
  slug: commonlands-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.commonlands.com; 24 tools listed.
  name: Commonlands Optics MCP Server
  slug: commonlands-optics-mcp-server
modified: '2026-11-04'
name: Commonlands Optics
nav: Providers
network: true
overview: 'Commonlands Optics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Optics, Lenses, Machine Vision, and Embedded Cameras.


  Commonlands Optics'' developer surface includes authentication, documentation, engineering blog, support, FAQ, YouTube channel, and 22 more developer resources.'
plans:
- name: Commonlands Optics Plans Pricing
  plan_count: 0
  slug: commonlands-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Commonlands Optics Rate Limits
  slug: commonlands-com-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Commonlands Optics Authentication
  slug: commonlands-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Commonlands Optics Domain Security
  slug: commonlands-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commonlands-com
tags:
- Company
- Optics
- Lenses
- Machine Vision
- Embedded Cameras
- Robotics
- E-Commerce
- MCP
website: https://commonlands.com/
---
