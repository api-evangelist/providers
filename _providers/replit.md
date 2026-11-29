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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Replit Agentic Access
  operation_count: 12
  slug: replit-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Deployments API from Replit — 2 operation(s) for deployments.
  name: Replit Deployments API
  slug: replit-deployments-api
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Repls API from Replit — 4 operation(s) for repls.
  name: Replit Repls API
  slug: replit-repls-api
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Users API from Replit — 3 operation(s) for users.
  name: Replit Users API
  slug: replit-users-api
artifact_total: 24
collections:
- collection_type: postman
  name: Replit Deployments API
  slug: postman-replit-deployments-api
- collection_type: postman
  name: Replit Deployments Repls API
  slug: postman-replit-repls-api
- collection_type: postman
  name: Replit Deployments Users API
  slug: postman-replit-users-api
- collection_type: open
  name: Replit Deployments API
  slug: open-replit-deployments-api
- collection_type: open
  name: Replit Deployments Repls API
  slug: open-replit-repls-api
- collection_type: open
  name: Replit Deployments Users API
  slug: open-replit-users-api
- collection_type: open
  name: Replit
  slug: open-replit
common:
- group: commercial
  href: https://artifacts.apis.io/replit/plans/replit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/replit/rate-limits/replit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/replit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/replit/finops/replit-finops.yml
  title: ''
  type: FinOps
  url: finops/replit-finops.yml
- group: other
  href: https://artifacts.apis.io/replit/capabilities/replit-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/replit-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/replit/overview
- group: agent
  href: https://artifacts.apis.io/replit/agentic-access/replit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/replit/security/replit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/replit/security/replit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/replit/authentication/replit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/repl-it
- group: company
  title: ''
  type: Website
  url: https://replit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replit.com
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.replit.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://replit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.replit.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replit.com/site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replit.com/site/privacy
- group: start
  title: ''
  type: Signup
  url: https://replit.com/signup
- group: start
  title: ''
  type: Login
  url: https://replit.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replit
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/replit/replit-py
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/replit
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replit.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.replit.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/replit/terms/replit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replit/privacy/replit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replit/compliance/replit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/replit-compliance.yml
- group: other
  href: https://artifacts.apis.io/replit/eligibility/replit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/replit/ai-preferences/replit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/replit/data-license/replit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replit-data-license.yml
created: '2026-01-02'
description: Replit is a cloud-based development platform that lets you create, run, and deploy software directly from your browser. It provides instant, containerized environments for many programming languages, real-time multiplayer collaboration, an integrated editor and terminal, built-in package management, version control, and AI coding assistance. Use the Replit API to manage Repls, deployments, and users programmatically.
examples:
- key_count: 4
  name: Replit Create Repl Example
  slug: replit-create-repl-example
finops:
- has_sources: true
  method: derived
  name: Replit Finops
  primary_unit: subscription
  service_category: ''
  slug: replit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/replit.png
json_schemas:
- name: Replit Repl
  property_count: 10
  slug: replit-repl
json_structures:
- name: Replit Repl Structure
  property_count: 0
  slug: replit-repl-structure
jsonld:
- class_count: 1
  name: Replit Context
  property_count: 19
  slug: replit-context
layout: provider
modified: '2026-05-19'
name: Replit
nav: Providers
network: true
overview: 'Replit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Deployments API, Repls API, and Users API. Tagged areas include Code, Compiling, Developer Tools, Development Environment, and Programming Language.


  The Replit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Replit''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, and 25 more developer resources.'
plans:
- name: Replit Plans Pricing
  plan_count: 9
  slug: replit-plans-pricing
- name: Replit Price Estimates
  plan_count: 0
  slug: replit-price-estimates
random_paper: 6
rate_limits:
- limit_count: 5
  name: Replit Rate Limits
  slug: replit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Replit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: replit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Replit API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 5
  slug: replit-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.0
    catalog_earned_first_party: 12.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 27.3
    contract_quality: 67.6
    developer_ergonomics: 44.0
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/replit/replit-2026-06-20T192905.png
security:
- kind: authentication
  name: Replit Authentication
  slug: replit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Replit Domain Security
  slug: replit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Replit Trust Center
  slug: replit-trust-center
  summary_line: SOC 2
slug: replit
tags:
- Code
- Compiling
- Developer Tools
- Development Environment
- Programming Language
- Version Control
website: https://replit.com
---
