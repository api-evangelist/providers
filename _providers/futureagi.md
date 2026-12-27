---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for evaluating, monitoring, and optimizing AI applications.
  name: Future AGI API
  slug: future-agi-api
- baseURL: https://api.futureagi.com
  baseurl_source: declared
  conformant_ops: 0
  description: API for evaluating, monitoring, and optimizing AI applications.
  name: Future AGI API API
  slug: future-agi-api-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/futureagi/mcp/futureagi-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/futureagi-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/futureagi/rules/futureagi-rules.yml
  title: ''
  type: Spectral
  url: rules/futureagi-rules.yml
- group: design
  href: https://artifacts.apis.io/futureagi/conformance/futureagi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/futureagi-conformance.yml
- group: operate
  href: https://artifacts.apis.io/futureagi/rate-limits/futureagi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/futureagi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/futureagi/plans/futureagi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/futureagi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/futureagi/changelog/futureagi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/futureagi-changelog.yml
- group: design
  href: https://artifacts.apis.io/futureagi/conventions/futureagi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/futureagi-conventions.yml
- group: design
  href: https://artifacts.apis.io/futureagi/conventions/futureagi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/futureagi-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://futureagi.com/security/
- group: auth
  href: https://artifacts.apis.io/futureagi/authentication/futureagi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/futureagi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/futureagi/llms/futureagi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futureagi-llms.txt
- group: agent
  href: https://artifacts.apis.io/futureagi/well-known/futureagi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/futureagi-well-known.yml
- group: other
  href: https://artifacts.apis.io/futureagi/hosts/futureagi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futureagi-hosts.yml
- group: other
  href: https://artifacts.apis.io/futureagi/vendors/futureagi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futureagi-vendors.yml
- group: build
  href: https://artifacts.apis.io/futureagi/packages/futureagi-packages.yml
  title: ''
  type: SDKs
  url: packages/futureagi-packages.yml
- group: build
  href: https://artifacts.apis.io/futureagi/packages/futureagi-packages.yml
  title: ''
  type: Packages
  url: packages/futureagi-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://futureagi.com/glossary/webhook/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.futureagi.com
- group: auth
  title: ''
  type: Security
  url: https://futureagi.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://futureagi.com/roadmap/
- group: operate
  title: ''
  type: ChangeLog
  url: https://futureagi.com/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.futureagi.com</code
- group: auth
  href: https://artifacts.apis.io/futureagi/security/futureagi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/futureagi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/futureagi/security/futureagi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/futureagi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/futureagi/security/futureagi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futureagi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://futureagi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.futureagi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.futureagi.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.futureagi.com/docs/sdk
- group: company
  title: ''
  type: Blog
  url: https://futureagi.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://futureagi.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://futureagi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://futureagi.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/future-agi
- group: commercial
  href: https://artifacts.apis.io/futureagi/terms/futureagi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/futureagi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/futureagi/privacy/futureagi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/futureagi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/futureagi/compliance/futureagi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/futureagi-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/future-agi/future-agi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/future-agi/agent-learning-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/future-agi/omega
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.futureagi.com/swagger.json
  - status: null
    url: https://docs.futureagi.com/openapi.json
  - status: 401
    url: https://api.futureagi.com/mcp
  - status: 200
    url: https://futureagi.com/
  reason: partner-login
  state: gated
created: '2026-10-20'
description: Future AGI provides a platform for building, testing, and optimizing AI agents at scale. Their services include simulation environments, synthetic data generation, agent IDEs, evaluation tools, optimization via AI, and real‑time monitoring. The company targets enterprises and startups, offering documentation, SDKs, and integrations to accelerate AI agent development and deployment.
finops:
- has_sources: true
  method: derived
  name: Future AGI Finops
  primary_unit: subscription
  service_category: ''
  slug: futureagi-finops
  template: false
image: https://futureagi.com/og-image.png
layout: provider
modified: '2026-10-20'
name: Future AGI
nav: Providers
network: true
overview: 'Future AGI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Platform, Agents, and Simulation.


  The Future AGI catalog on APIs.io includes 1 Spectral governance ruleset.


  Future AGI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Future AGI Plans Pricing
  plan_count: 5
  slug: futureagi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Future AGI Rate Limits
  slug: futureagi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Future AGI API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: futureagi-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.83
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 24.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 15.9
    contract_quality: 39.7
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 83.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/futureagi/futureagi-2026-11-03T132415.png
security:
- kind: authentication
  name: Future AGI Authentication
  slug: futureagi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Future AGI Domain Security
  slug: futureagi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Future AGI Vulnerability Disclosure
  slug: futureagi-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Future AGI Trust Center
  slug: futureagi-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: futureagi
tags:
- Company
- Artificial Intelligence
- Platform
- Agents
- Simulation
- Monitoring
website: https://futureagi.com/
---
