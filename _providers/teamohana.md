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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: TeamOhana Agentic Access
  operation_count: 14
  slug: teamohana-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.teamohana.us
  baseurl_source: declared
  description: The Discovery API from TeamOhana — 3 operation(s) for discovery.
  name: TeamOhana Discovery API
  slug: teamohana-discovery-api
- baseURL: https://api.teamohana.us
  baseurl_source: declared
  description: The Headcount API from TeamOhana — 2 operation(s) for headcount.
  name: TeamOhana Headcount API
  slug: teamohana-headcount-api
- baseURL: https://api.teamohana.us
  baseurl_source: declared
  description: The Scenario API from TeamOhana — 2 operation(s) for scenario.
  name: TeamOhana Scenario API
  slug: teamohana-scenario-api
- baseURL: https://api.teamohana.us
  baseurl_source: declared
  description: The SCIM API from TeamOhana — 3 operation(s) for scim.
  name: TeamOhana SCIM API
  slug: teamohana-scim-api
artifact_total: 19
collections:
- collection_type: open
  name: TeamOhana Public Discovery API
  slug: open-teamohana-discovery-api
- collection_type: open
  name: TeamOhana Public Discovery Headcount API
  slug: open-teamohana-headcount-api
- collection_type: open
  name: TeamOhana Public Discovery Scenario API
  slug: open-teamohana-scenario-api
- collection_type: open
  name: TeamOhana Public Discovery SCIM API
  slug: open-teamohana-scim-api
common:
- group: commercial
  href: https://artifacts.apis.io/teamohana/plans/teamohana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamohana-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/teamohana/capabilities/teamohana-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/teamohana-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/teamohana/openapi/_original/teamohana-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/teamohana-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/teamohana/authentication/teamohana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamohana-authentication.yml
- group: design
  href: https://artifacts.apis.io/teamohana/conventions/teamohana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teamohana-conventions.yml
- group: operate
  href: https://artifacts.apis.io/teamohana/rate-limits/teamohana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teamohana-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/teamohana/errors/teamohana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teamohana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teamohana/conformance/teamohana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teamohana-conformance.yml
- group: design
  href: https://artifacts.apis.io/teamohana/data-model/teamohana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teamohana-data-model.yml
- group: design
  href: https://artifacts.apis.io/teamohana/lifecycle/teamohana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teamohana-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamohana.us/
- group: agent
  href: https://artifacts.apis.io/teamohana/mcp/teamohana-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/teamohana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teamohana/llms/teamohana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamohana-llms.txt
- group: other
  href: https://artifacts.apis.io/teamohana/overlays/teamohana-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teamohana-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/teamohana/agentic-access/teamohana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teamohana-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/teamohana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.teamohana.us/faq/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.teamohana.us/faq/index.html
- group: auth
  href: https://artifacts.apis.io/teamohana/security/teamohana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teamohana-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.teamohana.com/
- group: auth
  href: https://artifacts.apis.io/teamohana/security/teamohana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamohana-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamohana.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.teamohana.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamohana.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamohana.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.teamohana.com/book-demo
- group: operate
  title: ''
  type: Support
  url: https://www.teamohana.com/contact-us
- group: company
  title: ''
  type: Website
  url: https://teamohana.com/
- group: commercial
  href: https://artifacts.apis.io/teamohana/terms/teamohana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teamohana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teamohana/privacy/teamohana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teamohana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teamohana/compliance/teamohana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/teamohana-compliance.yml
- group: other
  href: https://artifacts.apis.io/teamohana/eligibility/teamohana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teamohana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/teamohana/ai-preferences/teamohana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/teamohana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/teamohana/data-license/teamohana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/teamohana-data-license.yml
created: '2026-07-17'
description: TeamOhana is an HR-technology company that provides a headcount management and planning platform serving as a single source of truth for a company's people budget. It connects Finance, HR, and Talent Acquisition teams around real-time, approved headcount so organizations can plan, track, and control hiring against budget in one collaborative workflow rather than across disconnected spreadsheets. The platform integrates with HRIS, ATS, and financial planning systems (Workday, SAP SuccessFactors, Bamboo HR, HiBob, UKG, Personio, Namely, Greenhouse-class ATS, and Pigment). Its Public API exposes SCIM 2.0 user provisioning plus Headcount, Discovery, and Scenario endpoints for planning and reporting. TeamOhana is backed by Sierra Ventures and runs a security program that is SOC 2 and ISO 27001 certified (verified via its public trust center).
finops:
- has_sources: true
  method: derived
  name: TeamOhana Finops
  primary_unit: employee
  service_category: ''
  slug: teamohana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teamohana.png
layout: provider
modified: '2026-07-21'
name: TeamOhana
nav: Providers
network: true
overview: 'TeamOhana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Headcount API, Scenario API, and 1 more. Tagged areas include Company, Human Resources, Headcount Management, Headcount Planning, and Workforce Planning.


  The TeamOhana catalog on APIs.io includes 1 Spectral governance ruleset.


  TeamOhana''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, signup flow, support, and 27 more developer resources.'
plans:
- name: TeamOhana Plans Pricing
  plan_count: 7
  slug: teamohana-plans-pricing
- name: TeamOhana Price Estimates
  plan_count: 0
  slug: teamohana-price-estimates
random_paper: 18
rate_limits:
- limit_count: 1
  name: TeamOhana Rate Limits
  slug: teamohana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TeamOhana API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: teamohana-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 18.8
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/teamohana/teamohana-2026-08-17T082257.png
security:
- kind: authentication
  name: TeamOhana Authentication
  slug: teamohana-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TeamOhana Domain Security
  slug: teamohana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TeamOhana Trust Center
  slug: teamohana-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Pull TeamOhana headcount and forecast data
  slug: teamohana-pull-headcount
- name: Provision a user in TeamOhana via SCIM 2.0
  slug: teamohana-scim-provision-user
slug: teamohana
tags:
- Company
- Human Resources
- Headcount Management
- Headcount Planning
- Workforce Planning
- Talent Acquisition
- Finance
- SCIM
- Software-as-a-Service
website: https://teamohana.com/
---
