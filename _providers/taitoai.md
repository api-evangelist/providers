---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/taitoai/plans/taitoai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taitoai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://taito.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://taito.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://taito.ai/blog
- group: company
  title: ''
  type: About
  url: https://taito.ai/company
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taito.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taito.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.taito.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.taito.ai/
- group: agent
  href: https://artifacts.apis.io/taitoai/mcp/taitoai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taitoai-mcp.yml
- group: design
  href: https://artifacts.apis.io/taitoai/conformance/taitoai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taitoai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/taitoai/security/taitoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taitoai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/taitoai/llms/taitoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taitoai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/taitoai/terms/taitoai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taitoai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taitoai/privacy/taitoai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taitoai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taitoai/compliance/taitoai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taitoai-compliance.yml
- group: other
  href: https://artifacts.apis.io/taitoai/eligibility/taitoai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taitoai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taitoai/ai-preferences/taitoai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taitoai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taitoai/data-license/taitoai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taitoai-data-license.yml
created: '2026-07-17'
description: Taito.ai is an AI-native people operations (HRIS) platform headquartered in Helsinki, Finland, built for teams scaling from roughly 30 to 300 employees. It unifies the employee lifecycle in one system — a people directory, time-off and attendance, documents and eSignatures, and performance reviews — alongside AI "people agents" that handle onboarding, reminders, payroll reporting, and policy questions on demand from Slack, Claude, or any MCP-compatible tool. Every platform action is exposed over the Model Context Protocol rather than a public REST API. Pricing is a single per-seat tier covering both the people-ops and performance modules. The company is ISO 27001 certified and GDPR compliant, publishing audit reports on a Vanta-hosted Trust Center, and raised a $2.7M seed round led by Accel.
image: https://taito.ai/og-default.jpg
layout: provider
mcp_servers:
- description: ''
  name: Taito.ai MCP Server
  slug: taito-ai
modified: '2026-07-21'
name: Taito.ai
nav: Providers
network: true
overview: 'Taito.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Human Resources, People Operations, and HRIS.


  Taito.ai''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Taito.ai Plans Pricing
  plan_count: 2
  slug: taitoai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 20.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 19.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taitoai/taitoai-2026-09-02T162426.png
security:
- kind: domain-security
  name: Taito.ai Domain Security
  slug: taitoai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Taito.ai Trust Center
  slug: taitoai-trust-center
  summary_line: ISO 27001
slug: taitoai
tags:
- Company
- Artificial Intelligence
- Human Resources
- People Operations
- HRIS
- Performance Management
- Employee Experience
- AI Agents
- MCP
- Software-as-a-Service
- GDPR
- ISO 27001
website: https://taito.ai/
---
