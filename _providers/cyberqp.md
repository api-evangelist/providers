---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 2
  name: CyberQP Agentic Access
  operation_count: 28
  slug: cyberqp-agentic-access
  summary_line: 28 operations · 11 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The Account API from CyberQP, for account.
  name: CyberQP Account API
  slug: cyberqp-account-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The Auth API from CyberQP, for auth.
  name: CyberQP Auth API
  slug: cyberqp-auth-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The Customer API from CyberQP, for customer.
  name: CyberQP Customer API
  slug: cyberqp-customer-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The Events API from CyberQP, for events.
  name: CyberQP Events API
  slug: cyberqp-events-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The IdentityVerification API from CyberQP, for identityverification.
  name: CyberQP Identity Verification API
  slug: cyberqp-identityverification-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The jit API from CyberQP, for jit.
  name: CyberQP Jit API
  slug: cyberqp-jit-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The jit-policies API from CyberQP, for jit-policies.
  name: CyberQP Jit Policies API
  slug: cyberqp-jit-policies-api
- baseURL: https://ca.cyberqp.com
  baseurl_source: declared
  description: The Tenant API from CyberQP, for tenant.
  name: CyberQP Tenant API
  slug: cyberqp-tenant-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/cyberqp/agentic-access/cyberqp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberqp-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cyberqp/plans/cyberqp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyberqp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/rules/cyberqp-rules.yml
  title: ''
  type: Spectral
  url: rules/cyberqp-rules.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/json-ld/cyberqp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyberqp-context.jsonld
- group: design
  href: https://artifacts.apis.io/cyberqp/vocabulary/cyberqp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyberqp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cyberqp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/data-model/cyberqp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyberqp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cyberqp/changelog/cyberqp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyberqp-changelog.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/conventions/cyberqp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyberqp-conventions.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/lifecycle/cyberqp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyberqp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/errors/cyberqp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberqp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyberqp/conformance/cyberqp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyberqp-conformance.yml
- group: other
  href: https://artifacts.apis.io/cyberqp/overlays/cyberqp-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyberqp-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cyberqp/llms/cyberqp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberqp-llms.txt
- group: agent
  href: https://artifacts.apis.io/cyberqp/well-known/cyberqp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyberqp-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyberqp/hosts/cyberqp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyberqp-hosts.yml
- group: build
  href: https://artifacts.apis.io/cyberqp/integrations/cyberqp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cyberqp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cyberqp/vendors/cyberqp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyberqp-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cyberqp.com/collections/9372820471-getting-started
- group: auth
  href: https://artifacts.apis.io/cyberqp/scopes/cyberqp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyberqp-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cyberqp/authentication/cyberqp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyberqp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cyberqp/security/cyberqp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberqp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cyberqp.ai
- group: company
  title: ''
  type: About
  url: https://www.cyberqp.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.cyberqp.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cyberqp.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cyberqp.ai/free-trial
- group: start
  title: ''
  type: Login
  url: https://ca.panthera.cyberqp.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.cyberqp.com
- group: docs
  title: ''
  type: APIReference
  url: https://ca.cyberqp.com/api/docs
- group: operate
  title: ''
  type: Support
  url: https://help.cyberqp.com
- group: operate
  title: ''
  type: Contact
  url: https://www.cyberqp.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.cyberqp.ai/faq
- group: operate
  title: ''
  type: Roadmap
  url: https://www.cyberqp.ai/product-roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyberqp.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cyberqp.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.cyberqp.ai/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.getquickpass.com/hc/en-us/categories/1500001407702-Release-Notes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyberqp.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyberqp.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cyberqp/
- group: other
  title: ''
  type: X
  url: https://x.com/CyberQP
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CyberQP
created: '2026-12-15'
description: CyberQP (legal name Quickpass Cybersecurity; it was called Quickpass until it became CyberQP on 24 April 2023) is a privileged access management company based in North Vancouver, British Columbia. It builds for managed service providers (MSPs) and mid-market IT and security teams. Its Panthera platform finds admin accounts across client tenants, gives technicians just-in-time admin access, elevates applications rather than users, enforces MFA, and vaults and rotates credentials in a zero-knowledge vault, aiming for zero standing privilege. Its other products are QDesk and QGuard. CyberQP is backed by Arthur Ventures.
image: https://cdn.prod.website-files.com/6a1efbe832185a91668d0713/6a2ef2717a9c7089d9e7f3db_CyberQP.ai%20Logo%20Dark.svg
json_schemas:
- name: CreateJitAccountRequest
  property_count: 6
  slug: cyberqp-create-jit-account-request
- name: CreateJitAccountResponse
  property_count: 2
  slug: cyberqp-create-jit-account-response
- name: CustomerAccountsResponse
  property_count: 5
  slug: cyberqp-customer-accounts-response
- name: GetEventTypesResponse
  property_count: 2
  slug: cyberqp-get-event-types-response
- name: GetEventsResponse
  property_count: 5
  slug: cyberqp-get-events-response
- name: RefreshTokenResponseDto
  property_count: 5
  slug: cyberqp-refresh-token-response-dto
jsonld:
- class_count: 50
  name: Cyberqp Context
  property_count: 90
  slug: cyberqp-context
layout: provider
modified: '2026-12-17'
name: CyberQP
nav: Providers
network: true
overview: 'CyberQP publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Auth API, Customer API, and 5 more. Tagged areas include Company, Cybersecurity, Privileged Access Management, Identity and Access Management, and Managed Service Providers.


  The CyberQP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CyberQP''s developer surface includes changelog, getting-started guide, authentication, engineering blog, pricing, signup flow, documentation, and 36 more developer resources.'
plans:
- name: CyberQP Plans Pricing
  plan_count: 2
  slug: cyberqp-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: CyberQP Rate Limits
  slug: cyberqp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CyberQP API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 12
  slug: cyberqp-rules
scopes:
- name: CyberQP Scopes
  scope_count: 4
  slug: cyberqp-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.75
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 67.1
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CyberQP Authentication
  slug: cyberqp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CyberQP Domain Security
  slug: cyberqp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: audit-customer-admin-accounts
  slug: cyberqp-audit-customer-admin-accounts
  url: https://artifacts.apis.io/cyberqp/skills/cyberqp-audit-customer-admin-accounts.md
- name: provision-jit-admin-access
  slug: cyberqp-provision-jit-admin-access
  url: https://artifacts.apis.io/cyberqp/skills/cyberqp-provision-jit-admin-access.md
- name: review-tenant-events
  slug: cyberqp-review-tenant-events
  url: https://artifacts.apis.io/cyberqp/skills/cyberqp-review-tenant-events.md
- name: verify-end-user-identity
  slug: cyberqp-verify-end-user-identity
  url: https://artifacts.apis.io/cyberqp/skills/cyberqp-verify-end-user-identity.md
slug: cyberqp
tags:
- Company
- Cybersecurity
- Privileged Access Management
- Identity and Access Management
- Managed Service Providers
- Just-In-Time Access
- Password Management
website: https://www.cyberqp.ai
---
