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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Headless loyalty API integration by White Label Loyalty
  name: White Label Loyalty API
  slug: white-label-loyalty-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/llms/white-label-loyalty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/white-label-loyalty-llms.txt
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/well-known/white-label-loyalty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/white-label-loyalty-well-known.yml
- group: other
  href: https://artifacts.apis.io/white-label-loyalty/hosts/white-label-loyalty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/white-label-loyalty-hosts.yml
- group: other
  href: https://artifacts.apis.io/white-label-loyalty/vendors/white-label-loyalty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/white-label-loyalty-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whitelabel-loyalty.com/terms/
- group: build
  title: ''
  type: SDKs
  url: https://whitelabel-loyalty.com/technologies/customer-interface/sdk/
- group: commercial
  title: ''
  type: Pricing
  url: https://whitelabel-loyalty.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://whitelabel-loyalty.com/industries/media
- group: start
  title: ''
  type: GettingStarted
  url: https://kbase.whitelabel-loyalty.com/product/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whitelabel-loyalty.com/solutions/role/developer/
- group: company
  title: ''
  type: Blog
  url: https://whitelabel-loyalty.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WhiteLabel-Loyalty
- group: auth
  href: https://artifacts.apis.io/white-label-loyalty/security/white-label-loyalty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/white-label-loyalty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whitelabel-loyalty.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whitelabel-loyalty.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.whitelabel-loyalty.com/
coverage:
  checked: '2026-12-14'
  detail: The provider's documentation is HTML pages without a publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.whitelabel-loyalty.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: White Label Loyalty provides an enterprise-grade loyalty platform that enables businesses to design, launch, and manage customizable loyalty programmes. Their APIs let developers integrate points, rewards, and tiered benefits into web and mobile applications, supporting features such as real‑time balance queries, campaign management, and analytics. Trusted by major brands, the service focuses on scalability, security, and flexible branding to drive customer retention and revenue growth.
image: https://whitelabel-loyalty.com/og-default.png
layout: provider
modified: '2026-12-14'
name: White Label Loyalty
nav: Providers
network: true
overview: 'White Label Loyalty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Enterprise, and Platform.


  White Label Loyalty''s developer surface includes pricing, getting-started guide, engineering blog, documentation, API reference, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: White Label Loyalty Domain Security
  slug: white-label-loyalty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: white-label-loyalty
tags:
- Company
- Loyalty
- Enterprise
- Platform
website: https://whitelabel-loyalty.com
---
