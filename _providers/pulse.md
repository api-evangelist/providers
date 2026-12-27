---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API for managing Ivanti Connect Secure (formerly Pulse Connect Secure) VPN appliances. Provides endpoints for system configuration, user and role management, authentication server configuration, '
  name: Ivanti Connect Secure REST API
  slug: ivanti-connect-secure-rest-api
- description: REST API for managing Ivanti Policy Secure (formerly Pulse Policy Secure) network access control appliances.
  name: Ivanti Policy Secure REST API
  slug: ivanti-policy-secure-rest-api
- description: REST API for managing Ivanti Neurons for Zero Trust Access (nZTA), providing endpoints for managing zero trust access policies, gateways, and user access.
  name: Ivanti Neurons for Zero Trust Access REST API
  slug: ivanti-neurons-zero-trust-rest-api
artifact_total: 25
common:
- group: commercial
  href: https://artifacts.apis.io/pulse/finops/pulse-finops.yml
  title: ''
  type: FinOps
  url: finops/pulse-finops.yml
- group: other
  title: Ivanti
  type: ParentCompany
  url: https://apis.io/providers/ivanti/
- group: agent
  href: https://artifacts.apis.io/pulse/well-known/pulse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pulse-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pulse/well-known/pulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pulse-security.txt
- group: auth
  href: https://artifacts.apis.io/pulse/security/pulse-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pulse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pulse/security/pulse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pulse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pulse/conformance/pulse-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pulse-conformance.yml
- group: design
  href: https://artifacts.apis.io/pulse/conformance/pulse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pulse-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pulse/authentication/pulse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pulse-authentication.yml
- group: design
  href: https://artifacts.apis.io/pulse/errors/pulse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pulse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pulse/lifecycle/pulse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pulse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pulse/lifecycle/pulse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pulse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pulse/changelog/pulse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pulse-changelog.yml
- group: design
  href: https://artifacts.apis.io/pulse/conventions/pulse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pulse-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pulse/rate-limits/pulse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pulse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pulse/plans/pulse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pulse-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pulse/llms/pulse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulse-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ivanti.com/support/api
- group: docs
  title: ''
  type: APIReference
  url: https://help.ivanti.com/ps/help/en_US/ICS/22.x/apig/rest_api_soln_guide/landingpage.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ivanti.com/ps/help/en_US/ICS/22.x/apig/rest_api_soln_guide/ovw.htm
- group: operate
  title: ''
  type: Support
  url: https://www.ivanti.com/support
- group: build
  title: ''
  type: Postman
  url: https://help.ivanti.com/ps/help/en_US/ICS/22.x/apig/rest_api_soln_guide/ics_postman_apis.htm
- group: start
  title: ''
  type: Login
  url: https://hub.ivanti.com/
- group: auth
  href: https://artifacts.apis.io/pulse/security/pulse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pulse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pulse/security/pulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ivanti.com/products/connect-secure-vpn
- group: docs
  title: ''
  type: Documentation
  url: https://www.ivanti.com/support/product-documentation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ivanti.com/company/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ivanti.com/company/legal
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ivanticloud.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ivanti.com/blog
- group: operate
  title: ''
  type: Community
  url: https://forums.ivanti.com/s/welcome-pulse-secure?language=en_US
- group: build
  title: ''
  type: Integrations
  url: https://www.ivanti.com/partners
created: '2024-01-15'
description: 'Ivanti''s secure-access product family, formerly Pulse Secure, acquired by Ivanti in 2020. Three administrator-facing REST APIs configure and observe it: Ivanti Connect Secure for SSL VPN remote access, Ivanti Policy Secure for 802.1X and RADIUS/TACACS+ network access control, and Ivanti Neurons for Zero Trust Access for per-application ZTNA. Connect Secure and Policy Secure are customer-run appliances whose management API is reached at the customer''s own host; nZTA is a hosted tenant. All three are configuration and management interfaces rather than data-plane APIs — they change who can reach what on a corporate network. Ivanti publishes no OpenAPI and no SDK for any of them; the published contract is prose documentation with worked curl examples plus a customer-portal Postman collection.'
features:
- description: Secure remote access to corporate resources through SSL VPN tunnels with granular access policies.
  name: SSL VPN Remote Access
- description: Identity-aware, application-level access control without exposing network resources.
  name: Zero Trust Network Access
- description: Enforce security policies on endpoints before granting network access with 802.1X and agent-based checks.
  name: Network Access Control
- description: Integrate with MFA providers for strong authentication on VPN and network access.
  name: Multi-Factor Authentication
- description: Validate endpoint compliance with security policies before granting access.
  name: Host Checker
- description: Define granular access policies based on user roles, device type, and compliance status.
  name: Role-Based Access Control
finops:
- has_sources: false
  method: generated
  name: Pulse Finops
  primary_unit: request
  service_category: API
  slug: pulse-finops
  template: true
image: /assets/icons/pulse.png
integrations:
- description: Authenticate users against Active Directory for single sign-on and role mapping.
  name: Microsoft Active Directory
- description: Integrate with RADIUS for centralized authentication and accounting.
  name: RADIUS Servers
- description: Forward access logs and security events to SIEM platforms for monitoring and analysis.
  name: SIEM Platforms
- description: Integrate with mobile device management solutions for endpoint compliance verification.
  name: MDM Solutions
- description: Connect with SAML and OIDC identity providers for federated authentication.
  name: Identity Providers
layout: provider
modified: '2026-08-29'
name: Pulse
nav: Providers
network: true
overview: 'Pulse is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Ivanti Connect Secure REST API, and 2 more. Tagged areas include Ivanti, Network Security, Secure Access, SSL VPN, and VPN.


  Pulse''s developer surface includes authentication, changelog, API reference, getting-started guide, support, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Pulse Plans Pricing
  plan_count: 0
  slug: pulse-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Pulse Rate Limits
  slug: pulse-rate-limits
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    base: 33.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 45.2
  previous_composite: 37.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pulse/pulse-2026-06-20T192251.png
security:
- kind: authentication
  name: Pulse Authentication
  slug: pulse-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Pulse Domain Security
  slug: pulse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pulse Vulnerability Disclosure
  slug: pulse-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pulse Trust Center
  slug: pulse-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, FedRAMP, U.S. Federal Government Authorization to Operate (ATO), Common Criteria, IRAP, Cyber Essentials, SIG Lite, VPAT 2.4 / Section 508
slug: pulse
tags:
- Ivanti
- Network Security
- Secure Access
- SSL VPN
- VPN
- Zero Trust
- ZTNA
- Network Access Control
- Remote Access
- Identity and Access Management
- Security
- Pulse Secure
use_cases:
- description: Provide secure remote access to corporate applications and resources for distributed teams.
  name: Remote Workforce Access
- description: Implement zero trust security with per-application access controls and continuous verification.
  name: Zero Trust Architecture
- description: Securely enable bring-your-own-device access with endpoint compliance checking.
  name: BYOD Management
- description: Grant controlled, time-limited access to third-party partners and contractors.
  name: Partner and Contractor Access
website: https://www.ivanti.com/products/connect-secure-vpn
---
