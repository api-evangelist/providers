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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stellify platform API providing access to AI-powered features and project management.
  name: Stellify API
  slug: stellify-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/stellisoft-com/plans/stellisoft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stellisoft-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stellisoft-com/authentication/stellisoft-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stellisoft-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stellisoft-com/llms/stellisoft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellisoft-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stellisoft-com/well-known/stellisoft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stellisoft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stellisoft-com/hosts/stellisoft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellisoft-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellisoft-com/vendors/stellisoft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellisoft-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stellisoft-com/security/stellisoft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellisoft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellisoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stellisoft.com/stellify/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://stellisoft.com/stellify/documentation/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stellify-Software-Ltd
- group: start
  title: ''
  type: Login
  url: https://stellisoft.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://stellisoft.com/stellify/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stellisoft.com/stellify/privacy
- group: start
  title: ''
  type: SignUp
  url: https://api.stellisoft.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stellisoft.com/stellify/terms
coverage:
  checked: '2026-11-26'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: error
    url: https://stellisoft.com/openapi.json
  - status: error
    url: https://api.stellisoft.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stellify Software Ltd provides a platform that enables developers to integrate AI-powered features into their applications with minimal effort. The service offers tools for building, deploying, and managing AI models, along with comprehensive documentation, pricing details, and support resources. Their website hosts extensive guides, getting‑started tutorials, and a developer portal, while their GitHub organization contains open‑source SDKs and examples. Users can sign up for accounts, view pricing plans, and access privacy and terms of service information directly from the site. Stellify focuses on simplifying AI integration for modern software development workflows.
image: https://stellisoft.com/og-image.jpg
layout: provider
modified: '2026-11-26'
name: Stellify Software Ltd
nav: Providers
network: true
overview: 'Stellify Software Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Developer Tools, and Documentation.


  Stellify Software Ltd''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Stellify Software Ltd Plans Pricing
  plan_count: 6
  slug: stellisoft-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stellify Software Ltd Authentication
  slug: stellisoft-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stellify Software Ltd Domain Security
  slug: stellisoft-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellisoft-com
tags:
- Company
- Artificial Intelligence
- Platform
- Developer Tools
- Documentation
website: https://stellisoft.com/
---
