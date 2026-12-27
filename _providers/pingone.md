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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: PingOne Agentic Access
  operation_count: 17
  slug: pingone-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 1
apis:
- description: REST API for managing PingOne environments, users, populations, applications, identity providers, MFA, risk policies, and authentication flows. Authentication uses OAuth 2.0 access tokens obtained fro
  name: PingOne Platform API
  slug: platform-api
- description: 'REST API for the PingOne Advanced Identity Cloud tenant providing identity management, access management, and tenant operations. Supports two authentication methods - API key and secret for read-only '
  name: PingOne Advanced Identity Cloud API
  slug: advanced-identity-cloud-api
- baseURL: https://api.pingone.com
  baseurl_source: declared
  description: Manage OIDC/SAML applications.
  name: PingOne Applications API
  slug: pingone-applications-api
- baseURL: https://api.pingone.com
  baseurl_source: declared
  description: OAuth 2.0 token endpoints.
  name: PingOne Authentication API
  slug: pingone-authentication-api
- baseURL: https://api.pingone.com
  baseurl_source: declared
  description: Manage PingOne environments.
  name: PingOne Environments API
  slug: pingone-environments-api
- baseURL: https://api.pingone.com
  baseurl_source: declared
  description: Manage user populations inside an environment.
  name: PingOne Populations API
  slug: pingone-populations-api
- baseURL: https://api.pingone.com
  baseurl_source: declared
  description: Manage end-user identities.
  name: PingOne Users API
  slug: pingone-users-api
artifact_total: 19
collections:
- collection_type: open
  name: PingOne Platform Applications API
  slug: open-pingone-applications-api
- collection_type: open
  name: PingOne Platform Applications Authentication API
  slug: open-pingone-authentication-api
- collection_type: open
  name: PingOne Platform Applications Environments API
  slug: open-pingone-environments-api
- collection_type: open
  name: PingOne Platform Applications Populations API
  slug: open-pingone-populations-api
- collection_type: open
  name: PingOne Platform Applications Users API
  slug: open-pingone-users-api
- collection_type: open
  name: PingOne Platform API
  slug: open-pingone
common:
- group: other
  href: https://artifacts.apis.io/pingone/capabilities/pingone-capability-edges.yml
  title: PingOne Business Capability Map
  type: CapabilityMap
  url: capabilities/pingone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pingone/agentic-access/pingone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pingone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pingone/security/pingone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pingone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pingone/security/pingone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pingone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pingone/security/pingone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pingone/authentication/pingone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pingidentity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ping-identity
- group: company
  title: ''
  type: Website
  url: https://www.pingidentity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pingidentity.com/pingone/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.pingidentity.com/pingone/main/v1/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pingidentity.com/en/platform/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://www.pingidentity.com/en/try-ping.html
- group: company
  title: ''
  type: Blog
  url: https://www.pingidentity.com/en/resources/blog.html
- group: other
  href: https://artifacts.apis.io/pingone/compliance/pingone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pingone-compliance.yml
created: '2026-05-11'
description: PingOne is Ping Identity's cloud-based identity and access management platform providing authentication, authorization, single sign-on, MFA, identity verification, risk evaluation, and user lifecycle management for workforce and customer identities. The platform unifies Ping Identity capabilities into a multi-region cloud service across the US, EU, Canada, and Asia-Pacific. PingOne exposes a comprehensive REST Platform API secured with OAuth 2.0 access tokens issued by its authentication service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pingone.png
layout: provider
modified: '2026-09-16'
name: PingOne
nav: Providers
network: true
overview: 'PingOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Platform API, Applications API, Authentication API, and 4 more. Tagged areas include Identity, Authentication, Authorization, SSO, and Multi-Factor Authentication.


  The PingOne catalog on APIs.io includes 1 Spectral governance ruleset.


  PingOne''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 10 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PingOne API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: pingone-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 55.8
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pingone/pingone-2026-06-20T191715.png
security:
- kind: authentication
  name: PingOne Authentication
  slug: pingone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PingOne Domain Security
  slug: pingone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PingOne Vulnerability Disclosure
  slug: pingone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PingOne Trust Center
  slug: pingone-trust-center
  summary_line: SOC 2, ISO 27001
slug: pingone
tags:
- Identity
- Authentication
- Authorization
- SSO
- Multi-Factor Authentication
- Identity and Access Management
- CIAM
- Identity Federation
website: https://www.pingidentity.com
---
