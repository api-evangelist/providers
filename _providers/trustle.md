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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/trustle/authentication/trustle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustle-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustle/conformance/trustle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustle/well-known/trustle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustle-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustle/hosts/trustle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustle-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustle/integrations/trustle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustle/vendors/trustle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustle-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trustle.com/reference/
- group: auth
  href: https://artifacts.apis.io/trustle/security/trustle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trustle.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trustle.com/getting-started/introduction/
- group: company
  title: ''
  type: Blog
  url: https://www.trustle.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.trustle.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.trustle.com/integrations
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.trustle.com/trust-center
- group: company
  title: ''
  type: About
  url: https://www.trustle.com/about
- group: start
  title: ''
  type: Login
  url: https://console.trustle.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://console.trustle.io/auth/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustle
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustle.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustle.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustlesecurity
- group: other
  title: ''
  type: Listing
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-24'
description: Trustle is an identity security and access management platform that gives people and AI agents just-in-time access to cloud infrastructure, SaaS applications and code repositories. It routes high-risk access requests to a human owner for approval, revokes access when a task is done, and covers cloud infrastructure entitlement management (CIEM), identity lifecycle management, access review campaigns and securing agentic AI, with integrations for AWS, Azure, Google Cloud, Okta, Microsoft Entra ID, GitHub, Slack, Snowflake and others.
image: https://www.trustle.com/_emdash/api/media/file/01M5ZE8A10EAXE6MMSHN8NTZRC.png
layout: provider
modified: '2026-12-24'
name: Trustle
nav: Providers
network: true
overview: 'Trustle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Security, Identity and Access Management, Just-In-Time Access, and CIEM.


  Trustle''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, support, signup flow, and 16 more developer resources.'
plans:
- name: Trustle Plans Pricing
  plan_count: 0
  slug: trustle-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Trustle Rate Limits
  slug: trustle-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 23.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trustle Authentication
  slug: trustle-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trustle Domain Security
  slug: trustle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trustle
tags:
- Company
- Identity Security
- Identity and Access Management
- Just-In-Time Access
- CIEM
- Identity Governance
- AI Agents
- Cloud Security
website: https://www.trustle.com/
---
