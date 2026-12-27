---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- description: ComplyDo provides a SaaS platform for regulatory compliance mapping and monitoring. Documentation is available at the Getting Started page.
  name: ComplyDo API
  slug: complydo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/complydo/plans/complydo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complydo-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.complydo.io/trust
- group: design
  href: https://artifacts.apis.io/complydo/conformance/complydo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complydo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/complydo/llms/complydo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complydo-llms.txt
- group: other
  href: https://artifacts.apis.io/complydo/hosts/complydo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complydo-hosts.yml
- group: other
  href: https://artifacts.apis.io/complydo/vendors/complydo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complydo-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.complydo.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complydo.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/complydo/security/complydo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/complydo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/complydo/security/complydo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complydo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/complydo/security/complydo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complydo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.complydo.io/
coverage:
  checked: '2026-12-14'
  detail: Provider's documentation pages are static HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC specifications.
  evidence:
  - status: 200
    url: https://www.complydo.io/start
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: ComplyDo is a SaaS platform that helps organizations map regulatory requirements to internal policies, controls, and evidence. It provides tools for monitoring upcoming regulatory changes, breaking down obligations, linking requirements to controls, managing compliance projects, and tracking remediation actions. Users can collect and organize documentation, answer compliance questionnaires, and maintain multi-entity compliance across legal entities, all within a unified interface.
image: https://cdn.prod.website-files.com/69f24810e38c6cb2a4865758/69f36f8f26a9e455a09dc93c_ComplyDo.svg
layout: provider
modified: '2026-12-14'
name: ComplyDo
nav: Providers
network: true
overview: ComplyDo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Compliance, Regulatory, and Automation.
plans:
- name: ComplyDo Plans Pricing
  plan_count: 1
  slug: complydo-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 17.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ComplyDo Domain Security
  slug: complydo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ComplyDo Vulnerability Disclosure
  slug: complydo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ComplyDo Trust Center
  slug: complydo-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: complydo
tags:
- Company
- Software-as-a-Service
- Compliance
- Regulatory
- Automation
website: https://www.complydo.io/
---
