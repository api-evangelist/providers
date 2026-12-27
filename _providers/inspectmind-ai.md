---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for InspectMind AI platform, documented at the developer portal. No machine-readable contract found.
  name: InspectMind AI API
  slug: inspectmind-ai-api-2
- baseURL: https://api.inspectmind.ai
  baseurl_source: declared
  description: InspectMind AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: InspectMind AI API
  slug: inspectmind-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/inspectmind-ai/plans/inspectmind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inspectmind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inspectmind-ai/rules/inspectmind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/inspectmind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/inspectmind-ai/vocabulary/inspectmind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inspectmind-ai-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.inspectmind.ai/trust
- group: design
  href: https://artifacts.apis.io/inspectmind-ai/conformance/inspectmind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inspectmind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inspectmind-ai/llms/inspectmind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inspectmind-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/well-known/inspectmind-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inspectmind-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/well-known/inspectmind-ai-checker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inspectmind-ai-checker-security.txt
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/well-known/inspectmind-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inspectmind-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/inspectmind-ai/well-known/inspectmind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inspectmind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/inspectmind-ai/hosts/inspectmind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inspectmind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/inspectmind-ai/vendors/inspectmind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inspectmind-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspectmind.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.inspectmind.ai/help-center
- group: auth
  title: ''
  type: Security
  url: https://www.inspectmind.ai/enterprise/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.inspectmind.ai/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspectmind.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inspectmind.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inspectmind.ai/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.inspectmind.ai/guides/ai-plan-checking
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.inspectmind.ai/developers
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/security/inspectmind-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inspectmind-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/security/inspectmind-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inspectmind-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inspectmind-ai/security/inspectmind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspectmind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inspectmind.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.inspectmind.ai/api/mcp
  - status: 401
    url: https://checker.inspectmind.ai/api/mcp
  - status: 200
    url: https://www.inspectmind.ai
  reason: partner-login
  state: gated
created: '2026-12-17'
description: InspectMind AI (Y Combinator) helps builders catch issues early with evidence‑backed AI plan review led by construction and software veterans. The platform automates plan checking, code compliance verification, and building permit review, reducing manual comments and RFIs. It offers AI‑driven analysis of construction drawings, enabling faster, more accurate QA/QC for architects, engineers, and contractors.
image: https://www.inspectmind.ai/og/default.png
layout: provider
modified: '2026-12-17'
name: InspectMind AI
nav: Providers
network: true
overview: 'InspectMind AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Plan Review, and Automation.


  The InspectMind AI catalog on APIs.io includes 1 Spectral governance ruleset.


  InspectMind AI''s developer surface includes support, pricing, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: InspectMind AI Plans Pricing
  plan_count: 4
  slug: inspectmind-ai-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: InspectMind AI API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: inspectmind-ai-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 15.1
      score: 34.9
      weight: 0.15
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: InspectMind AI Domain Security
  slug: inspectmind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InspectMind AI Vulnerability Disclosure
  slug: inspectmind-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: InspectMind AI Trust Center
  slug: inspectmind-ai-trust-center
  summary_line: SOC 2
slug: inspectmind-ai
tags:
- Company
- Artificial Intelligence
- Construction
- Plan Review
- Automation
website: https://www.inspectmind.ai
---
