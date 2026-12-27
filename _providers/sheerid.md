---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Sheerid Webhooks
  slug: sheerid-webhooks
common:
- group: design
  href: https://artifacts.apis.io/sheerid/asyncapi/sheerid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sheerid-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/sheerid/authentication/sheerid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sheerid-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sheerid/llms/sheerid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sheerid-llms.txt
- group: other
  href: https://artifacts.apis.io/sheerid/hosts/sheerid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sheerid-hosts.yml
- group: other
  href: https://artifacts.apis.io/sheerid/vendors/sheerid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sheerid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sheerid.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.sheerid.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sheerid.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sheerid.com/privacy-overview/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sheerid.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sheerid.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sheerid.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sheerid.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sheerid.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sheerid.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sheerid
- group: auth
  href: https://artifacts.apis.io/sheerid/security/sheerid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheerid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sheerid.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sheerid.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SheerID provides an identity verification engine and audience data platform that enables brands to instantly confirm consumer eligibility against 200K+ authoritative data sources. The platform lets marketers collect verified, permissioned data and deliver protected, personalized offers to specific audiences such as students, military, educators, healthcare workers, seniors and others. It is used across industries including retail, media, travel, telecom and consumer software for customer acquisition and loyalty programs.
image: https://www.sheerid.com/wp-content/uploads/2025/02/sheerid-share-preview_1200-630.png
layout: provider
modified: '2026-12-21'
name: SheerID
nav: Providers
network: true
overview: 'SheerID is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Verification, Audience Data Platform, Marketing, Customer Acquisition, and Customer Loyalty.


  The SheerID catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SheerID''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 11 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SheerID Authentication
  slug: sheerid-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SheerID Domain Security
  slug: sheerid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sheerid
tags:
- Identity Verification
- Audience Data Platform
- Marketing
- Customer Acquisition
- Customer Loyalty
- Offer Protection
- Audience Network
- Affinity Network
website: https://www.sheerid.com/
---
