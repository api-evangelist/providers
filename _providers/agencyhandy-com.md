---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AgencyHandy REST API for leads, clients, orders etc.
  name: AgencyHandy API
  slug: agencyhandy-api
artifact_total: 5
asyncapis:
- description: ''
  name: Agencyhandy Com Webhooks
  slug: agencyhandy-com-webhooks
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agencyhandy.com/terms-conditions/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agencyhandy.com/getting-started/introduction
- group: commercial
  href: https://artifacts.apis.io/agencyhandy-com/plans/agencyhandy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agencyhandy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agencyhandy-com/asyncapi/agencyhandy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agencyhandy-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/agencyhandy-com/authentication/agencyhandy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agencyhandy-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agencyhandy-com/llms/agencyhandy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agencyhandy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agencyhandy-com/a2a/agencyhandy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agencyhandy-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agencyhandy-com/well-known/agencyhandy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agencyhandy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agencyhandy-com/hosts/agencyhandy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agencyhandy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agencyhandy-com/vendors/agencyhandy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agencyhandy-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgencyHandy
- group: auth
  href: https://artifacts.apis.io/agencyhandy-com/security/agencyhandy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agencyhandy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencyhandy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agencyhandy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agencyhandy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agencyhandy.com/
- group: operate
  title: ''
  type: Support
  url: https://www.agencyhandy.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.agencyhandy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agencyhandy.com/pricing-plan/
- group: start
  title: ''
  type: SignUp
  url: https://app.agencyhandy.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agencyhandy.com/privacy-policy/
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.agencyhandy.com/
- group: commercial
  href: https://artifacts.apis.io/agencyhandy-com/terms/agencyhandy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agencyhandy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agencyhandy-com/privacy/agencyhandy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agencyhandy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agencyhandy-com/eligibility/agencyhandy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agencyhandy-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agencyhandy/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agencyhandy/ahr
coverage:
  detail: No OpenAPI/AsyncAPI/GraphQL spec found; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://docs.agencyhandy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agency Handy provides client portal software for agencies, enabling management of clients, projects, invoices, and payments from a single platform. The service offers features such as client management, agency management, productized services, subscription management, and integrates with pricing plans, roadmaps, and a blog. It targets agencies seeking streamlined operations and offers a free trial and demo options.
image: https://dtscwu3g38rxp.cloudfront.net/wp-content/uploads/2026/06/24193910/agency-handy-og.jpg
layout: provider
modified: '2026-10-31'
name: Agency Handy
nav: Providers
network: true
overview: 'Agency Handy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agency, Software-as-a-Service, Client Portal, Project Management, and Invoicing.


  The Agency Handy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Agency Handy''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Agency Handy Plans Pricing
  plan_count: 9
  slug: agencyhandy-com-plans-pricing
random_paper: 7
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agencyhandy-com/agencyhandy-com-2026-12-08T091523.png
security:
- kind: authentication
  name: Agency Handy Authentication
  slug: agencyhandy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agency Handy Domain Security
  slug: agencyhandy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agencyhandy-com
tags:
- Agency
- Software-as-a-Service
- Client Portal
- Project Management
- Invoicing
website: https://agencyhandy.com/
---
