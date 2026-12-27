---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API reference for CSFaaS GRC platform
  name: CSFaaS API
  slug: csfaas-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/csfaas-com/plans/csfaas-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/csfaas-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.csfaas.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.csfaas.com/#disclosure
- group: auth
  href: https://artifacts.apis.io/csfaas-com/authentication/csfaas-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/csfaas-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/csfaas-com/llms/csfaas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/csfaas-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/csfaas-com/well-known/csfaas-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/csfaas-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/csfaas-com/well-known/csfaas-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/csfaas-com-security.txt
- group: auth
  href: https://artifacts.apis.io/csfaas-com/well-known/csfaas-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/csfaas-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/csfaas-com/well-known/csfaas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/csfaas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/csfaas-com/hosts/csfaas-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/csfaas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/csfaas-com/vendors/csfaas-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/csfaas-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.csfaas.com/terms_and_conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.csfaas.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.csfaas.com/privacy_policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.csfaas.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.csfaas.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.csfaas.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.csfaas.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CSFAAS
- group: auth
  href: https://artifacts.apis.io/csfaas-com/security/csfaas-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/csfaas-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/csfaas-com/security/csfaas-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/csfaas-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/csfaas-com/security/csfaas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csfaas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.csfaas.com
coverage:
  checked: '2026-12-23'
  detail: The API documentation at https://api.csfaas.com is a JavaScript‑rendered SPA with no discoverable OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://api.csfaas.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: CSFaaS provides a governance, risk and compliance (GRC) workspace hosted on a managed cloud platform (MCP). Clients can query frameworks, controls, risks, policies, vendors and audits via the MCP server at https://mcp.csfaas.com/mcp. The service supports AI assistants like Claude and ChatGPT to retrieve GRC information, enabling organizations to streamline compliance workflows and risk assessments.
image: https://www.csfaas.com/assets/CSFaaS_og.png
layout: provider
modified: '2026-12-23'
name: CSFaaS
nav: Providers
network: true
overview: 'CSFaaS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Governance, Risk Management, Compliance, and Cloud Platform.


  CSFaaS''s developer surface includes authentication, pricing, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: CSFaaS Plans Pricing
  plan_count: 3
  slug: csfaas-com-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CSFaaS Authentication
  slug: csfaas-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CSFaaS Domain Security
  slug: csfaas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CSFaaS Vulnerability Disclosure
  slug: csfaas-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CSFaaS Trust Center
  slug: csfaas-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: csfaas-com
tags:
- Company
- Governance
- Risk Management
- Compliance
- Cloud Platform
website: https://www.csfaas.com
---
