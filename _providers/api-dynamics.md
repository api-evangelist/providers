---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The APIDynamics platform provides AI-driven API security and observability including API discovery, traffic analysis, real-time risk scoring, adaptive MFA, Zero Trust enforcement, shadow/zombie API de
  name: API Dynamics Platform
  slug: api-dynamics-platform
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/api-dynamics/plans/api-dynamics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-dynamics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-dynamics/rate-limits/api-dynamics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-dynamics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-dynamics/finops/api-dynamics-finops.yml
  title: ''
  type: FinOps
  url: finops/api-dynamics-finops.yml
- group: auth
  href: https://artifacts.apis.io/api-dynamics/security/api-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-dynamics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apidynamics
- group: company
  title: ''
  type: Website
  url: https://www.apidynamics.com
- group: company
  title: ''
  type: Blog
  url: https://www.apidynamics.com/news
- group: start
  title: ''
  type: SignUp
  url: https://www.apidynamics.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.apidynamics.com/contact-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.apidynamics.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.apidynamics.com/documentation
- group: agent
  href: https://artifacts.apis.io/api-dynamics/mcp/api-dynamics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/api-dynamics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/api-dynamics/authentication/api-dynamics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-dynamics-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-dynamics/conventions/api-dynamics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-dynamics-conventions.yml
- group: design
  href: https://artifacts.apis.io/api-dynamics/conformance/api-dynamics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-dynamics-conformance.yml
- group: design
  href: https://artifacts.apis.io/api-dynamics/lifecycle/api-dynamics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-dynamics-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/api-dynamics/packages/api-dynamics-packages.yml
  title: ''
  type: Packages
  url: packages/api-dynamics-packages.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.apidynamics.com/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.apidynamics.com/llms.txt
created: '2026-03-26'
description: APIDynamics is an AI-driven API security and observability platform that empowers enterprises to gain real-time visibility and secure every API endpoint with intelligent, automated analytics. The platform provides adaptive MFA, real-time risk scoring, Zero Trust enforcement, API discovery, shadow and zombie API detection, BOLA/BFLA detection, sensitive data tracking, and anomaly detection — all within a unified dashboard.
features:
- description: Automatically scan traffic, code, gateways, and ingress to build a complete API inventory with no blind spots, detecting shadow APIs and zombie APIs.
  name: API Discovery
- description: Continuously assess and score API risk in real time using AI and machine learning to analyze traffic patterns and detect anomalies that may indicate an attack.
  name: Real-Time Risk Scoring
- description: Adaptive MFA that adjusts authentication requirements based on risk level, securing every API call including machine-to-machine and non-human interactions.
  name: Adaptive Multi-Factor Authentication
- description: Unified control plane with Zero Trust enforcement ensuring no API call is trusted by default and all requests are continuously validated.
  name: Zero Trust Enforcement
- description: Detect Broken Object Level Authorization (BOLA) and Broken Function Level Authorization (BFLA) vulnerabilities — the top API security risks identified by OWASP.
  name: BOLA and BFLA Detection
- description: Track and monitor sensitive data flowing through API calls to identify data exposure risks and ensure compliance.
  name: Sensitive Data Tracking
- description: AI-powered security analysis that predicts and counters new attack patterns, including security for AI/ML API endpoints.
  name: AI Security for APIs
- description: Embed API security testing and traffic insights into DevOps and CI/CD pipelines for shift-left security practices.
  name: CI/CD Integration
finops:
- has_sources: false
  method: generated
  name: API Dynamics Finops
  primary_unit: request
  service_category: API
  slug: api-dynamics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-dynamics.png
integrations:
- description: Integrates with CI/CD pipeline tools to embed API security testing throughout the software development lifecycle.
  name: CI/CD Pipelines
- description: Integrates with API gateway solutions to provide traffic analysis and security enforcement at the gateway layer.
  name: API Gateways
layout: provider
mcp_servers:
- description: Remote MCP server at www.apidynamics.com over HTTP; 9 tools listed.
  name: API Dynamics MCP Server
  slug: apidynamics-site-mcp
modified: '2026-09-02'
name: API Dynamics
nav: Providers
network: true
overview: 'API Dynamics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Security, API Discovery, API Observability, Zero Trust, and API Intelligence.


  API Dynamics'' developer surface includes engineering blog, signup flow, support, documentation, authentication, and 14 more developer resources.'
plans:
- name: API Dynamics Plans Pricing
  plan_count: 0
  slug: api-dynamics-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: API Dynamics Rate Limits
  slug: api-dynamics-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 20.3
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/api-dynamics/api-dynamics-2026-06-20T172204.png
security:
- kind: authentication
  name: API Dynamics Authentication
  slug: api-dynamics-authentication
  summary_line: apiKey/oauth2/openIdConnect/hmac/totp · 5 schemes
- kind: domain-security
  name: API Dynamics Domain Security
  slug: api-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: api-dynamics
tags:
- API Security
- API Discovery
- API Observability
- Zero Trust
- API Intelligence
use_cases:
- description: Continuously assess and improve the security posture of all APIs across the organization using automated scanning and risk scoring.
  name: API Security Posture Management
- description: Discover and remediate shadow APIs and zombie APIs that create security blind spots and compliance risks.
  name: Shadow API Elimination
- description: Implement Zero Trust security for API access with adaptive MFA and continuous verification of every API call.
  name: Zero Trust API Access
- description: Track sensitive data in API traffic to meet compliance requirements and prevent unauthorized data exposure.
  name: Compliance and Data Protection
website: https://www.apidynamics.com
---
