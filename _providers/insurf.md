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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/insurf/security/insurf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insurf-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.insurf.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.insurf.io/docs
- group: auth
  title: ''
  type: Security
  url: https://www.insurf.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://www.insurf.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.insurf.io/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insurf.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.insurf.io/terms
- group: start
  title: ''
  type: Login
  url: https://www.insurf.io/login
- group: operate
  title: ''
  type: Support
  url: mailto:pilot@insurf.io
- group: start
  title: ''
  type: Demo
  url: https://www.insurf.io/demo
- group: auth
  href: https://artifacts.apis.io/insurf/well-known/insurf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insurf-security.txt
- group: agent
  href: https://artifacts.apis.io/insurf/well-known/insurf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insurf-well-known.yml
- group: auth
  href: https://artifacts.apis.io/insurf/security/insurf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insurf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insurf/security/insurf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurf-domain-security.yml
- group: design
  href: https://artifacts.apis.io/insurf/lifecycle/insurf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/insurf-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/insurf/changelog/insurf-changelog.yml
  title: Insurf changelog artifact
  type: ChangeLog
  url: changelog/insurf-changelog.yml
- group: agent
  href: https://artifacts.apis.io/insurf/llms/insurf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insurf-llms.txt
- group: commercial
  href: https://artifacts.apis.io/insurf/terms/insurf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insurf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insurf/privacy/insurf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insurf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insurf/eligibility/insurf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insurf-eligibility.yml
created: '2026-07-17'
description: 'Insurf, Inc. is a Y Combinator-backed healthcare company building an end-to-end prior-authorization and denial-appeals platform. Its flagship product, Inveto, is a denial-management workbench that turns denial letters, clinical evidence, and payer policy snapshots into source-cited prior-authorization templates and appeal packets for staff review and physician attestation before staff-controlled filing and outcome tracking. A second product, Surely, is a deterministic twelve-month health-plan cost engine for true-cost plan selection (coming soon). Insurf operates in private pilot: production PHI remains disabled behind customer BAAs, vendor coverage, technical gates, and founder go-live approval, and the company publishes public trust surfaces — security, privacy, terms, status, changelog, methodology, and documentation — for customer and diligence review.'
image: https://www.insurf.io/denial-automation-og
layout: provider
mcp_servers:
- description: Remote MCP server at insurf.io over HTTP; 2 tools listed.
  name: Insurf MCP Server
  slug: insurf
modified: '2026-07-19'
name: Insurf
nav: Providers
network: true
overview: 'Insurf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Prior Authorization, and Denial Appeals.


  Insurf''s developer surface includes documentation, changelog, support, and 18 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 16.6
      score: 21.4
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 38.1
  previous_composite: 23.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insurf/insurf-2026-07-25T222627.png
security:
- kind: domain-security
  name: Insurf Domain Security
  slug: insurf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Insurf Vulnerability Disclosure
  slug: insurf-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Insurf Trust Center
  slug: insurf-trust-center
  summary_line: trust center published
slug: insurf
tags:
- Company
- Healthcare
- Health Insurance
- Prior Authorization
- Denial Appeals
- Revenue Cycle Management
- Insurance
- Artificial Intelligence
- Y Combinator
website: https://www.insurf.io
---
