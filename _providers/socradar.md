---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: For security teams. Standard APIs integrate platform intelligence from an organization's licensed SOCRadar modules (ASM vulnerabilities and digital footprint, brand protection, dark web monitoring, DR
  name: SOCRadar Standard APIs
  slug: socradar-standard-apis
- description: For MSSPs, vendors and mature enterprises. Advanced APIs provide raw, high-fidelity threat intelligence feeds (for example ransomware intelligence, advanced phishing, threat actor malware) beyond stan
  name: SOCRadar Advanced APIs
  slug: socradar-advanced-apis
- description: For partners and platform operators. The Multi-Tenant API gives programmatic control of the tenant lifecycle -- provisioning, updating and archiving tenant companies, license tiering and SKUs, ecosyst
  name: SOCRadar Multi-Tenant Management APIs
  slug: socradar-multi-tenant-management-apis
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/socradar/plans/socradar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socradar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socradar/conventions/socradar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socradar-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.socradar.io/
- group: auth
  href: https://artifacts.apis.io/socradar/authentication/socradar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socradar-authentication.yml
- group: design
  href: https://artifacts.apis.io/socradar/lifecycle/socradar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/socradar-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/socradar/llms/socradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socradar-llms.txt
- group: auth
  href: https://artifacts.apis.io/socradar/well-known/socradar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socradar-security.txt
- group: auth
  href: https://artifacts.apis.io/socradar/well-known/socradar-ioc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socradar-ioc-security.txt
- group: agent
  href: https://artifacts.apis.io/socradar/well-known/socradar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socradar-well-known.yml
- group: other
  href: https://artifacts.apis.io/socradar/hosts/socradar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/socradar-hosts.yml
- group: build
  href: https://artifacts.apis.io/socradar/integrations/socradar-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/socradar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/socradar/vendors/socradar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/socradar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/socradar/security/socradar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/socradar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/socradar/security/socradar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socradar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socradar/security/socradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socradar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socradar.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://socradar.io/socradar-apis/
- group: company
  title: ''
  type: Blog
  url: https://socradar.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://socradar.io/press-release/
- group: commercial
  title: ''
  type: Pricing
  url: https://socradar.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://socradar.io/start-free/
- group: start
  title: ''
  type: Login
  url: https://platform.socradar.com/login
- group: operate
  title: ''
  type: Support
  url: https://socradar.io/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socradar.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socradar.io/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://socradar.io/security/hall-of-fame/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SOCRadar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socradar
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/socradar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UClUyizkV30njCwQUcPhJ_qg
coverage:
  checked: '2026-12-24'
  detail: socradar.io/socradar-apis/ describes Standard, Advanced and Multi-Tenant Management APIs with only example /v2 paths, while the API reference at platform.socradar.com/docs 302-redirects to /login?next=/docs and no OpenAPI, GraphQL, AsyncAPI or WSDL contract is published on socradar.io, platform.socradar.com or the SOCRadar GitHub account (which holds only an XSOAR content fork).
  evidence:
  - status: 200
    url: https://socradar.io/socradar-apis/
  - status: 302
    url: https://platform.socradar.com/docs
  - status: 404
    url: https://platform.socradar.com/openapi.json
  - status: 404
    url: https://platform.socradar.com/swagger.json
  - status: 404
    url: https://platform.socradar.com/graphql
  reason: customer-only-docs
  state: gated
created: '2026-12-22'
description: SOCRadar (SOCRadar Cyber Intelligence Inc.) is an extended threat intelligence (XTI) company whose platform combines cyber threat intelligence, advanced dark web monitoring, autonomous external attack surface management, brand protection and supply chain intelligence to help organizations detect, prioritize and prevent cyber attacks. It offers Standard, Advanced and Multi-Tenant Management APIs, keyed per customer and managed through an API Management Dashboard, so security teams can feed platform alerts, incidents and intelligence into SIEM, SOAR, TIP and ticketing tools, alongside free tools such as CVE and IOC radars.
image: https://socradar.io/wp-content/themes/srpoc/assets/images/platform/cti-dashboard.png
layout: provider
modified: '2026-12-24'
name: SOCRadar
nav: Providers
network: true
overview: 'SOCRadar is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Threat Intelligence, Dark Web Monitoring, and Attack Surface Management.


  SOCRadar''s developer surface includes authentication, engineering blog, pricing, signup flow, support, YouTube channel, and 24 more developer resources.'
plans:
- name: SOCRadar Plans Pricing
  plan_count: 12
  slug: socradar-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: SOCRadar Rate Limits
  slug: socradar-rate-limits
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 83.3
    operational_transparency: 14.3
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SOCRadar Authentication
  slug: socradar-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SOCRadar Domain Security
  slug: socradar-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SOCRadar Vulnerability Disclosure
  slug: socradar-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SOCRadar Trust Center
  slug: socradar-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: socradar
tags:
- Company
- Cybersecurity
- Threat Intelligence
- Dark Web Monitoring
- Attack Surface Management
- Brand Protection
- Digital Risk Protection
website: https://socradar.io/
---
