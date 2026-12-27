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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is referenced in the company's documentation site but no machine‑readable contract was found.
  name: Segura API
  slug: segura-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/segura-security/conformance/segura-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/segura-security-conformance.yml
- group: agent
  href: https://artifacts.apis.io/segura-security/llms/segura-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segura-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/segura-security/well-known/segura-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/segura-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/segura-security/hosts/segura-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/segura-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/segura-security/vendors/segura-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/segura-security-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://segura.security/company/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segura.security/policies-and-terms/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.segura.security/solution_center
- group: auth
  title: ''
  type: Security
  url: https://segura.security/services/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segura.security/privacy-and-cookie-statement
- group: company
  title: ''
  type: Newsroom
  url: https://segura.security/company/press
- group: company
  title: ''
  type: Blog
  url: https://segura.security/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.segura.security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.senhasegura.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/segura-security/security/segura-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segura-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.segura.security
- group: other
  href: https://artifacts.apis.io/segura-security/privacy/segura-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/segura-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/segura-security/compliance/segura-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/segura-security-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://segura.security/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.segura.security/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-05'
  detail: OpenAPI endpoints return empty files with no operations, and no other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.segura.security/openapi.json
  - status: 200
    url: https://segura.security/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Segura provides a comprehensive Identity Security Platform that secures privileged access, endpoint privilege management, multi‑cloud identity security, DevOps secrets management, certificate lifecycle, and remote access. It serves enterprises across industries, offering audit, compliance, and threat detection capabilities, with a focus on reducing risk and simplifying access governance.
image: https://segura.security/openGraphs/og_6.png
layout: provider
modified: '2026-10-03'
name: Segura
nav: Providers
network: true
overview: 'Segura is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Privileged Access Management, and Cloud.


  Segura''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 23.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 26.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/segura-security/segura-security-2026-11-03T142953.png
security:
- kind: domain-security
  name: Segura Domain Security
  slug: segura-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: segura-security
tags:
- Company
- Security
- Identity
- Privileged Access Management
- Cloud
website: https://www.segura.security
---
