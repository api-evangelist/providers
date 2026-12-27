---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 35.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: API Spyder is a SaaS-based, agentless external discovery service that provides an attacker's view into an organization's public-facing API hosts, hosting providers, and API-specific exposures includin
  name: Cequence API Spyder
  slug: cequence-api-spyder
- description: API Sentinel is the Cequence API posture and compliance module that continuously inventories internal and external APIs, classifies sensitive data flows, scores API risk against governance policies, a
  name: Cequence API Sentinel
  slug: cequence-api-sentinel
- description: API Spartan provides runtime protection against malicious and unwanted API traffic, including account takeover, credential stuffing, scraping, gift-card fraud, and other business logic abuse, with ML-
  name: Cequence API Spartan
  slug: cequence-api-spartan
- description: API Security Testing extends Cequence into shift-left, performing pre-production OpenAPI conformance and vulnerability testing against the OWASP API Security Top 10, feeding results back into Sentinel
  name: Cequence API Security Testing
  slug: cequence-api-security-testing
- description: Cequence Defender is a reverse-proxy deployed inline with API traffic, enforcing API policies, filtering malicious traffic, and providing real-time detection and mitigation through active traffic insp
  name: Cequence Defender
  slug: cequence-defender
- description: 'Enterprise AI Gateway that makes applications agent-ready through governed Model Context Protocol integration. Register a REST API from its OpenAPI spec (or proxy a third-party remote MCP server) and '
  name: Cequence AI Gateway
  slug: cequence-ai-gateway
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/cequence/rate-limits/cequence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cequence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cequence/finops/cequence-finops.yml
  title: ''
  type: FinOps
  url: finops/cequence-finops.yml
- group: auth
  href: https://artifacts.apis.io/cequence/security/cequence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cequence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cequence/security/cequence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cequence-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cequence-security
- group: company
  title: ''
  type: Website
  url: https://www.cequence.ai/
- group: other
  title: ''
  type: Solutions
  url: https://www.cequence.ai/products/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.cequence.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.cequence.ai/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cequence.ai/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cequence.ai/privacy/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.cequence.ai/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aigateway.cequence.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aigateway.cequence.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aigateway.cequence.ai/docs/remote-mcp-servers/cequence-ai-gateway
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cequenceai
- group: agent
  href: https://artifacts.apis.io/cequence/well-known/cequence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cequence-well-known.yml
- group: build
  href: https://artifacts.apis.io/cequence/packages/cequence-packages.yml
  title: ''
  type: Packages
  url: packages/cequence-packages.yml
- group: build
  href: https://artifacts.apis.io/cequence/packages/cequence-packages.yml
  title: ''
  type: SDKs
  url: packages/cequence-packages.yml
- group: auth
  href: https://artifacts.apis.io/cequence/scopes/cequence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cequence-scopes.yml
- group: design
  href: https://artifacts.apis.io/cequence/conformance/cequence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cequence-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cequence.ai/compliance/
- group: design
  href: https://artifacts.apis.io/cequence/lifecycle/cequence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cequence-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cequence/security/cequence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cequence-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cequence.ai/responsible-disclosure-policy/
- group: agent
  href: https://artifacts.apis.io/cequence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cequence/plans/cequence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cequence-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cequence.ai/legal/saas-ai-gateway-end-user-license-agreement/
- group: start
  title: ''
  type: Login
  url: https://aigateway.cequence.ai/login
- group: commercial
  href: https://artifacts.apis.io/cequence/terms/cequence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cequence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cequence/privacy/cequence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cequence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cequence/compliance/cequence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cequence-compliance.yml
- group: other
  href: https://artifacts.apis.io/cequence/eligibility/cequence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cequence-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cequence/data-license/cequence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cequence-data-license.yml
created: '2025-01-08'
description: Cequence Security delivers the Unified API Protection (UAP) platform, combining external API attack-surface discovery, posture and compliance analysis, inline runtime protection, and testing into a single solution for defending web applications, APIs, and AI endpoints against business logic abuse, bot attacks, and fraud. The Cequence product family is organized into API Spyder (agentless external discovery), API Sentinel (API inventory, posture, and compliance), API Spartan (runtime bot and abuse defense), API Security Testing (shift-left OpenAPI conformance and vulnerability testing), and Cequence Defender (inline reverse-proxy enforcement of API policy).
finops:
- has_sources: true
  method: derived
  name: Cequence Security Finops
  primary_unit: ''
  service_category: ''
  slug: cequence-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cequence.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aigateway.cequence.ai over HTTP requiring OAuth; 25 tools listed.
  name: Cequence AI Gateway MCP
  slug: cequence-ai-gateway-mcp
modified: '2026-09-05'
name: Cequence Security
nav: Providers
network: true
overview: 'Cequence Security is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Protection, API Discovery, API Security, Application Security, and Attack Surface.


  Cequence Security''s developer surface includes engineering blog, documentation, API reference, and 31 more developer resources.'
plans:
- name: Cequence Security Plans Pricing
  plan_count: 0
  slug: cequence-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Cequence Security Rate Limits
  slug: cequence-rate-limits
scopes:
- name: Cequence Security Scopes
  scope_count: 5
  slug: cequence-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    base: 39.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 42.9
  previous_composite: 44.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cequence/cequence-2026-06-20T174136.png
security:
- kind: authentication
  name: Cequence Security Authentication
  slug: cequence-authentication
  summary_line: oauth2/openIdConnect/apiKey/http · 12 schemes
- kind: domain-security
  name: Cequence Security Domain Security
  slug: cequence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cequence Security Vulnerability Disclosure
  slug: cequence-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Cequence Security Trust Center
  slug: cequence-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: Audit and right-size agent activity on Cequence AI Gateway
  slug: cequence-audit-agent-activity
  url: https://artifacts.apis.io/cequence/skills/cequence-audit-agent-activity.md
- name: Onboard a least-privilege agent on Cequence AI Gateway
  slug: cequence-onboard-governed-agent
  url: https://artifacts.apis.io/cequence/skills/cequence-onboard-governed-agent.md
- name: Register a private-network MCP server with Cequence AI Gateway
  slug: cequence-register-private-mcp-server
  url: https://artifacts.apis.io/cequence/skills/cequence-register-private-mcp-server.md
slug: cequence
tags:
- AI Protection
- API Discovery
- API Security
- Application Security
- Attack Surface
- Bot Management
- Business Logic Abuse
- CNAPP
- Cybersecurity
- Fraud Prevention
- Unified API Protection
website: https://www.cequence.ai/
---
