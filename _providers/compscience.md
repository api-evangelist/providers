---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.compscience.com/trust/
- group: agent
  href: https://artifacts.apis.io/compscience/llms/compscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compscience-llms.txt
- group: other
  href: https://artifacts.apis.io/compscience/hosts/compscience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compscience-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compscience.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compscience.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.compscience.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.compscience.com/blog
- group: auth
  href: https://artifacts.apis.io/compscience/security/compscience-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/compscience-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/compscience/security/compscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compscience.com/
- group: commercial
  href: https://artifacts.apis.io/compscience/terms/compscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compscience/privacy/compscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compscience/compliance/compscience-compliance.yml
  title: ''
  type: Attestations
  url: compliance/compscience-compliance.yml
- group: other
  href: https://artifacts.apis.io/compscience/eligibility/compscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compscience-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compscience/ai-preferences/compscience-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compscience-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compscience/data-license/compscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compscience-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: All attempts to fetch OpenAPI specs from api.compscience.com returned 403 Forbidden, and no machine‑readable contract was found on the portal site.
  evidence:
  - status: 403
    url: https://api.compscience.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: CompScience provides AI‑driven workers’ compensation insurance and safety analytics for construction, manufacturing, retail and other industries. Their platform combines predictive risk models, real‑time video safety monitoring, and active commercial insurance products to help brokers and clients reduce claims, improve safety training, and streamline underwriting.
image: https://www.compscience.com/wp-content/uploads/2025/05/logo.png
layout: provider
modified: '2026-10-10'
name: CompScience
nav: Providers
network: true
overview: 'CompScience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Workers Compensation, Safety Analytics, AI-powered Safety, Risk Management, and Insurance Brokers.


  CompScience''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 15.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compscience/compscience-2026-11-03T125025.png
security:
- kind: domain-security
  name: CompScience Domain Security
  slug: compscience-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: CompScience Trust Center
  slug: compscience-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: compscience
tags:
- Workers Compensation
- Safety Analytics
- AI-powered Safety
- Risk Management
- Insurance Brokers
- Construction
- Manufacturing
- Retail
website: https://www.compscience.com/
---
