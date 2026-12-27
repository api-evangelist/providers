---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Primero Agentic Access
  operation_count: 7
  slug: primero-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: The Auth API from Primero, for auth.
  name: Primero Auth API
  slug: primero-auth-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/primero/agentic-access/primero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/primero-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/primero/rules/primero-rules.yml
  title: ''
  type: Spectral
  url: rules/primero-rules.yml
- group: agent
  href: https://artifacts.apis.io/primero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/primero/conventions/primero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/primero-conventions.yml
- group: design
  href: https://artifacts.apis.io/primero/errors/primero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/primero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/primero/conformance/primero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primero-conformance.yml
- group: other
  href: https://artifacts.apis.io/primero/overlays/primero-browser-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/primero-browser-overlay.yaml
- group: other
  href: https://artifacts.apis.io/primero/hosts/primero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/primero-hosts.yml
- group: build
  href: https://artifacts.apis.io/primero/integrations/primero-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/primero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/primero/vendors/primero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/primero-vendors.yml
- group: auth
  href: https://artifacts.apis.io/primero/authentication/primero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/primero/security/primero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/primero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/primero/security/primero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/primero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/primero/security/primero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.primero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.primero.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.primero.com/browser-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.primero.com/index.html
- group: start
  title: ''
  type: Login
  url: https://app.primero.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primero.com/privacy-clients?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primero.com/terms
- group: auth
  title: ''
  type: Security
  url: https://primero.com/security
- group: company
  title: ''
  type: Careers
  url: https://primero.com/careers
- group: company
  title: ''
  type: About
  url: https://primero.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.primero.com/privacy-clients?lang=en
created: '2026-12-23'
description: Primero (Primero AI, S. de R.L. de C.V., based in Mexico City) builds Primia, a sovereign AI platform for large Latin American enterprises, with ontology, agents, business intelligence and internal-apps products deployed on the customer's own data and permissions. Its developer documentation covers Agent Studio, database Connections, Photon events, sign-in and workforce access, a browser session (BFF) API with a published OpenAPI document, and a planned SCIM provisioning integration. All APIs run on installation-specific origins supplied by the customer's administrator.
image: https://primero.com/og/en/home.jpg
layout: provider
modified: '2026-12-23'
name: Primero
nav: Providers
network: true
overview: 'Primero publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Auth API. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise, and Latin America.


  The Primero catalog on APIs.io includes 1 Spectral governance ruleset.


  Primero''s developer surface includes authentication, documentation, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Primero Plans Pricing
  plan_count: 0
  slug: primero-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Primero Rate Limits
  slug: primero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Primero API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: primero-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 47.4
    developer_ergonomics: 41.3
    discoverability: 57.1
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Primero Authentication
  slug: primero-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Primero Domain Security
  slug: primero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Primero Vulnerability Disclosure
  slug: primero-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Primero Trust Center
  slug: primero-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: primero-auth-login-flow
  slug: primero-auth-login-flow
  url: https://artifacts.apis.io/primero/skills/primero-auth-login-flow.md
- name: primero-browser-session-sign-in
  slug: primero-browser-session-sign-in
  url: https://artifacts.apis.io/primero/skills/primero-browser-session-sign-in.md
slug: primero
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise
- Latin America
- Authentication
- Business Intelligence
- Event
website: https://www.primero.com/
---
