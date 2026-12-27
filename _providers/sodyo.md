---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Software Development Kit for Qapture-enabling a mobile application to scan Sodyo codes; the CMS Application Provider Module issues the project application key (enabled via portalsupport@qapture.co). P
  name: Sodyo / Qapture SDK
  slug: sodyo-qapture-sdk
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sodyo/authentication/sodyo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sodyo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sodyo/llms/sodyo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sodyo-llms.txt
- group: agent
  href: https://artifacts.apis.io/sodyo/mcp/sodyo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sodyo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sodyo/well-known/sodyo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sodyo-well-known.yml
- group: other
  href: https://artifacts.apis.io/sodyo/hosts/sodyo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sodyo-hosts.yml
- group: other
  href: https://artifacts.apis.io/sodyo/vendors/sodyo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sodyo-vendors.yml
- group: build
  href: https://artifacts.apis.io/sodyo/packages/sodyo-packages.yml
  title: ''
  type: SDKs
  url: packages/sodyo-packages.yml
- group: build
  href: https://artifacts.apis.io/sodyo/packages/sodyo-packages.yml
  title: ''
  type: Packages
  url: packages/sodyo-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.sodyo.com
- group: auth
  href: https://artifacts.apis.io/sodyo/security/sodyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sodyo-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qapture.co/cms-user-guide
- group: start
  title: ''
  type: Login
  url: https://cms.sodyo.com
- group: operate
  title: ''
  type: Support
  url: https://www.sodyo.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sodyo.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.sodyo.com/press
- group: company
  title: ''
  type: About
  url: https://www.sodyo.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sodyo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sodyo.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sodyotech/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/SodyoLTD
created: '2026-12-22'
description: Sodyo (Sodyo Ltd) is a deep-tech company that develops visual identity and recognition infrastructure for Physical AI, giving machines and cameras a deterministic way to identify specific physical targets through its patented long-range scannable codes. Its technology underpins specialized brands across autonomous systems (RangeMark), interactive engagement (Qapture, with a web-based content management system), security (Verimark) and logistics (Zimark). Sodyo publishes a CMS user guide but no public developer API documentation.
image: https://static.wixstatic.com/media/a574b9_6b38f1199ed44af19150eda9936e4623~mv2.png/v1/fill/w_2500,h_1395,al_c/a574b9_6b38f1199ed44af19150eda9936e4623~mv2.png
layout: provider
mcp_servers:
- description: Hosted documentation MCP server (GitBook-powered) for the Sodyo / Qapture CMS User Guide, advertised in the provider's own llms.txt ("Agents can also search and read this documentation through its MCP
  name: Sodyo CMS User Guide Docs MCP Server
  slug: sodyo-cms-user-guide-docs-mcp-server
modified: '2026-12-24'
name: Sodyo
nav: Providers
network: true
overview: 'Sodyo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Computer Vision, Visual Identification, and Scannable Codes.


  Sodyo''s developer surface includes authentication, documentation, support, engineering blog, YouTube channel, and 15 more developer resources.'
plans:
- name: Sodyo Plans Pricing
  plan_count: 0
  slug: sodyo-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Sodyo Rate Limits
  slug: sodyo-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sodyo Authentication
  slug: sodyo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sodyo Domain Security
  slug: sodyo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sodyo
tags:
- Company
- Physical AI
- Computer Vision
- Visual Identification
- Scannable Codes
- Machine Readable Identity
- Interactive Engagement
website: https://www.sodyo.com
---
