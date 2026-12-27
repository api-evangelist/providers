---
access_model:
  confidence: high
  label: Free tier plus paid plans
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://edgelabs.ai/pricing
  - https://github.com/agent-defense/parallax
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Self-hosted HTTP API of Parallax, the Apache-2.0 runtime security engine Scalarr publishes for AI agents. Two endpoints: POST /evaluate takes a lifecycle event (message.before, tool.before, tool.after'
  name: Parallax Evaluation API
  slug: parallax-evaluation-api
- description: The HTTP API behind the AI EdgeLabs customer console at portal.edgelabs.ai. Confirmed live on 2026-08-13 - every path under /api/ answered HTTP 401 with a structured JSON envelope {"message","status",
  name: AI EdgeLabs Portal API
  slug: ai-edgelabs-portal-api
artifact_total: 10
asyncapis:
- description: ''
  name: Scalarr Parallax Webhooks
  slug: scalarr-parallax-webhooks
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/agent-defense/parallax/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://scalarr.io
- group: company
  title: ''
  type: Website
  url: https://edgelabs.ai
- group: company
  title: ''
  type: Blog
  url: https://edgelabs.ai/blog
- group: company
  title: ''
  type: Blog
  url: https://scalarr.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://edgelabs.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.edgelabs.ai
- group: operate
  title: ''
  type: Support
  url: https://edgelabs.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agent-defense
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/agent-defense/parallax#-roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalarr.io/document/services_agreement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgelabs.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalarr.io/document/scalarr-privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgelabs.ai/privacy-notice
- group: agent
  href: https://artifacts.apis.io/scalarr/llms/scalarr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalarr-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalarr/well-known/scalarr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalarr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/scalarr/well-known/scalarr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scalarr-security.txt
- group: auth
  href: https://artifacts.apis.io/scalarr/security/scalarr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scalarr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scalarr/security/scalarr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scalarr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scalarr/security/scalarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalarr-domain-security.yml
- group: build
  href: https://artifacts.apis.io/scalarr/packages/scalarr-packages.yml
  title: ''
  type: Packages
  url: packages/scalarr-packages.yml
- group: build
  href: https://artifacts.apis.io/scalarr/cli/scalarr-cli.yml
  title: ''
  type: CLI
  url: cli/scalarr-cli.yml
- group: operate
  href: https://artifacts.apis.io/scalarr/changelog/scalarr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scalarr-changelog.yml
- group: design
  href: https://artifacts.apis.io/scalarr/lifecycle/scalarr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scalarr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scalarr/conformance/scalarr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalarr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/scalarr/authentication/scalarr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalarr-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalarr/conventions/scalarr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scalarr-conventions.yml
- group: design
  href: https://artifacts.apis.io/scalarr/errors/scalarr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalarr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalarr/asyncapi/scalarr-parallax-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scalarr-parallax-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/scalarr/plans/scalarr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalarr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scalarr/rate-limits/scalarr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalarr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalarr/terms/scalarr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scalarr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scalarr/privacy/scalarr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scalarr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scalarr/eligibility/scalarr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scalarr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scalarr/data-license/scalarr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scalarr-data-license.yml
created: '2026-07-17'
description: 'Scalarr Inc. is a cybersecurity company that now operates primarily as AI EdgeLabs (edgelabs.ai), an AI-native runtime detection and response platform for workloads, containers, GPU environments, AI agents and edge infrastructure, with local inference, zero data egress, and out-of-the-box NIS2 and Cyber Resilience Act control mapping in its Compliance Center. It publishes Parallax, an Apache-2.0 runtime security engine for AI agents written in Rust, which ships as a single binary exposing a two-endpoint HTTP evaluation API (POST /evaluate, GET /health) plus a proxy mode that sits between an agent and the LLM API, 54 curated rules across five evaluator engines, and first-party integrations for OpenClaw, Claude Code and the Codex CLI. Scalarr''s original business - the machine-learning mobile ad-fraud Protection Suite and DeepView on scalarr.io - appears dormant: the site is still served but its content and sitemap have not been updated since 2022-2023 and api.scalarr.io answers
  every path with a default OpenResty 404. Scalarr is a portfolio company of Speedinvest. The hosted AI EdgeLabs platform API at portal.edgelabs.ai/api/ is real but undocumented and authentication-gated; no OpenAPI, AsyncAPI, GraphQL schema or MCP server is published for any surface.'
finops:
- has_sources: true
  method: derived
  name: Scalarr Finops
  primary_unit: node
  service_category: ''
  slug: scalarr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalarr.png
layout: provider
modified: '2026-08-13'
name: Scalarr
nav: Providers
network: true
overview: 'Scalarr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Runtime Security, AI Agent Security, and Container Security.


  The Scalarr catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Scalarr''s developer surface includes engineering blog, pricing, signup flow, support, CLI, changelog, authentication, and 28 more developer resources.'
plans:
- name: Scalarr Plans Pricing
  plan_count: 4
  slug: scalarr-plans-pricing
- name: Scalarr Price Estimates
  plan_count: 0
  slug: scalarr-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Scalarr Rate Limits
  slug: scalarr-rate-limits
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 49.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 51.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scalarr/scalarr-2026-08-17T081729.png
security:
- kind: authentication
  name: Scalarr Authentication
  slug: scalarr-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Scalarr Domain Security
  slug: scalarr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scalarr Vulnerability Disclosure
  slug: scalarr-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: scalarr
tags:
- Company
- Cybersecurity
- Runtime Security
- AI Agent Security
- Container Security
- Kubernetes
- Edge Computing
- Vulnerability Management
- Compliance
- NIS2
- Machine Learning
- Artificial Intelligence
- Open Source
- Fraud Prevention
- Mobile Ad Fraud
website: https://scalarr.io
---
