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
- description: GraphQL API for the Sonrai Cloud Permissions Firewall platform — exempt, protect, quarantine, and disable cloud IAM access. Bearer-token authenticated; reference documentation is gated behind the Auth
  name: Sonrai GraphQL API
  slug: sonrai-graphql-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sonraisecurity.com/feed/
- group: company
  title: ''
  type: Website
  url: https://sonraisecurity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sonraisecurity.com/cpf-public/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sonraisecurity.com/cpf-public/
- group: commercial
  title: ''
  type: Pricing
  url: https://sonraisecurity.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.sonraisecurity.com/SignUp
- group: start
  title: ''
  type: Login
  url: https://app.sonraisecurity.com/Login
- group: company
  title: ''
  type: Blog
  url: https://sonraisecurity.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://sonraisecurity.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonraisecurity.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonraisecurity.com/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonraisecurity
- group: auth
  href: https://artifacts.apis.io/sonrai-security/authentication/sonrai-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonrai-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/sonrai-security/conformance/sonrai-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonrai-security-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sonrai-security/security/sonrai-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonrai-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sonrai-security/well-known/sonrai-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonrai-security-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sonrai-security/llms/sonrai-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonrai-security-llms.txt
- group: other
  href: https://artifacts.apis.io/sonrai-security/privacy/sonrai-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonrai-security-privacy-policy.yml
created: '2026-07-17'
description: Sonrai Security is a cloud identity and access security company whose Cloud Permissions Firewall (CPF) enforces least-privilege access across AWS, Azure, and Google Cloud by quarantining unused IAM identities, protecting sensitive permissions, and disabling unused services and regions without disrupting developers. The platform also ships WALLy, an AI-driven Cloud PAM agent that grants just-in-time privileged access through Slack and Teams, and offers agentic AI security consulting. Sonrai exposes a GraphQL API for the platform (endpoint https://app.sonraisecurity.com/graphql), documented in its CPF developer docs; platform and API access authenticate through an Auth0-backed OpenID Connect identity provider at login.sonraisecurity.com. Sonrai Security is backed by Menlo Ventures.
image: https://sonraisecurity.com/wp-content/uploads/sonrai-logo-sharing.png
layout: provider
modified: '2026-10-06'
name: Sonrai Security
nav: Providers
network: true
overview: 'Sonrai Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Identity and Access Management, and CIEM.


  Sonrai Security''s developer surface includes documentation, pricing, signup flow, engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 33.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonrai-security/sonrai-security-2026-09-02T160229.png
security:
- kind: authentication
  name: Sonrai Security Authentication
  slug: sonrai-security-authentication
  summary_line: oauth2/openIdConnect/http · 2 schemes
- kind: domain-security
  name: Sonrai Security Domain Security
  slug: sonrai-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonrai-security
tags:
- Company
- Security
- Cloud Security
- Identity and Access Management
- CIEM
- Cloud Permissions
- Least Privilege
- GraphQL
website: https://sonraisecurity.com
---
