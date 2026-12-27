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
api_count: 1
apis:
- description: Frontier Health provides the Juno AI teammate API for automating administrative tasks in healthcare systems.
  name: Frontier Health API
  slug: frontier-health-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.frontierhealth.ai/security
- group: agent
  href: https://artifacts.apis.io/frontier-health/llms/frontier-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontier-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/frontier-health/well-known/frontier-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frontier-health-security.txt
- group: auth
  href: https://artifacts.apis.io/frontier-health/well-known/frontier-health-frontierhealth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frontier-health-frontierhealth-security.txt
- group: agent
  href: https://artifacts.apis.io/frontier-health/well-known/frontier-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontier-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/frontier-health/hosts/frontier-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontier-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontier-health/vendors/frontier-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontier-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frontierhealth.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.frontierhealth.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frontierhealth.ai/privacy-notice
- group: auth
  href: https://artifacts.apis.io/frontier-health/security/frontier-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frontier-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frontier-health/security/frontier-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frontier-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/frontier-health/security/frontier-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontier-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frontierhealth.ai/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.frontierhealth.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Frontier Health provides a supportive AI teammate, Juno, that automates repetitive, high‑volume administrative tasks across existing healthcare systems. By streamlining workflows, it helps teams keep patient care moving efficiently while maintaining control, auditability, and integration with current tools.
layout: provider
modified: '2026-12-16'
name: Frontier Health
nav: Providers
network: true
overview: Frontier Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Automation, and Administration.
random_paper: 28
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Frontier Health Domain Security
  slug: frontier-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Frontier Health Vulnerability Disclosure
  slug: frontier-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Frontier Health Trust Center
  slug: frontier-health-trust-center
  summary_line: ISO 27001, GDPR
slug: frontier-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Automation
- Administration
website: https://www.frontierhealth.ai/
---
