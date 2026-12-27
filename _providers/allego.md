---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for the Allego sales enablement platform enabling programmatic access to video coaching sessions, content libraries, learning modules, certifications, rep readiness assessments, conversation '
  name: Allego API
  slug: allego-api
- description: First-party hosted Model Context Protocol server shipped with Allego 9 that exposes Allego deal intelligence, content and enablement to any MCP-compatible AI copilot. Verified live at https://mcp.alle
  name: Allego MCP API Server
  slug: allego-mcp-api-server
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/allego/security/allego-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/allego-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/allego/security/allego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allego-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allego.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.allego.com/platform/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.allego.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allego.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.allego.com/support/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allego/
- group: other
  title: ''
  type: X
  url: https://twitter.com/allegosoftware
- group: commercial
  href: https://artifacts.apis.io/allego/plans/allego-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allego-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/allego/rate-limits/allego-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allego-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allego/finops/allego-finops.yml
  title: ''
  type: FinOps
  url: finops/allego-finops.yml
- group: agent
  href: https://artifacts.apis.io/allego/mcp/allego-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allego-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allego/well-known/allego-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allego-well-known.yml
- group: agent
  href: https://artifacts.apis.io/allego/llms/allego-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allego-llms.txt
- group: auth
  href: https://artifacts.apis.io/allego/authentication/allego-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allego-authentication.yml
- group: design
  href: https://artifacts.apis.io/allego/conformance/allego-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allego-conformance.yml
- group: auth
  href: https://artifacts.apis.io/allego/security/allego-trust-center.yml
  title: ''
  type: Compliance
  url: security/allego-trust-center.yml
- group: design
  href: https://artifacts.apis.io/allego/lifecycle/allego-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allego-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allego.com/
- group: design
  href: https://artifacts.apis.io/allego/conventions/allego-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allego-conventions.yml
- group: design
  href: https://artifacts.apis.io/allego/errors/allego-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allego-problem-types.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allego.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allego.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allegosoftware
- group: start
  title: ''
  type: Login
  url: https://my.allego.com/login.do
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.allego.com/
- group: commercial
  href: https://artifacts.apis.io/allego/terms/allego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allego/privacy/allego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allego/compliance/allego-compliance.yml
  title: ''
  type: Attestations
  url: compliance/allego-compliance.yml
- group: other
  href: https://artifacts.apis.io/allego/eligibility/allego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allego-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allego/ai-preferences/allego-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allego-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allego/data-license/allego-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allego-data-license.yml
created: '2026-06-13'
description: Allego is an AI-powered sales enablement and revenue training platform providing a REST API for managing video coaching, content libraries, certifications, rep readiness assessments, conversation intelligence, and deal intelligence to help revenue teams improve performance.
finops:
- has_sources: false
  method: generated
  name: Allego Finops
  primary_unit: ''
  service_category: ''
  slug: allego-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allego.png
layout: provider
mcp_servers:
- description: Allego ships a first-party, hosted Model Context Protocol server — marketed as the "Allego MCP API Server" and shipped as part of Allego 9 — that exposes deal intelligence, content and enablement to a
  name: Allego MCP API Server
  slug: allego-mcp-api-server
modified: '2026-08-14'
name: Allego
nav: Providers
network: true
overview: 'Allego is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Enablement, Sales Training, Video Coaching, Content Management, and Conversation Intelligence.


  Allego''s developer surface includes documentation, engineering blog, pricing, support, authentication, and 28 more developer resources.'
plans:
- name: Allego Plans Pricing
  plan_count: 4
  slug: allego-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Allego Rate Limits
  slug: allego-rate-limits
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allego/allego-2026-06-20T171529.png
security:
- kind: authentication
  name: Allego Authentication
  slug: allego-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Allego Domain Security
  slug: allego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Allego Trust Center
  slug: allego-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR, UK Data Protection Law (UKDPL), CCPA, FINRA 17a-3 / 17a-4, FDA 21 CFR Part 11, EU AI Act
slug: allego
tags:
- Sales Enablement
- Sales Training
- Video Coaching
- Content Management
- Conversation Intelligence
- Deal Intelligence
- Revenue Enablement
- Certification
- Artificial Intelligence
website: https://www.allego.com/
---
