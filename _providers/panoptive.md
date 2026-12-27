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
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/panoptive/changelog/panoptive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/panoptive-changelog.yml
- group: auth
  href: https://artifacts.apis.io/panoptive/security/panoptive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/panoptive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/panoptive/security/panoptive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/panoptive-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/panoptive/lifecycle/panoptive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/panoptive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/panoptive/conformance/panoptive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panoptive-conformance.yml
- group: other
  href: https://artifacts.apis.io/panoptive/hosts/panoptive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/panoptive-hosts.yml
- group: other
  href: https://artifacts.apis.io/panoptive/vendors/panoptive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/panoptive-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.panoptive.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://panoptive.com/status
- group: auth
  title: ''
  type: Security
  url: https://panoptive.com/security
- group: auth
  href: https://artifacts.apis.io/panoptive/security/panoptive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panoptive-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.panoptive.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://panoptive.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://panoptive.com/terms
- group: company
  title: ''
  type: Website
  url: https://panoptive.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://panoptive.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://panoptive.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://panoptive.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panoptive.com/terms
coverage:
  checked: '2026-12-23'
  detail: Panoptive's site (panoptive.com, rendered) describes a sign-in clinical-operations agent platform with a Vanta trust portal, but publishes no API reference, developer docs, SDK, llms.txt or machine-readable contract, and api.panoptive.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://panoptive.com/
  - status: 404
    url: https://panoptive.com/llms.txt
  - status: 404
    url: https://api.panoptive.com/
  - status: 200
    url: https://trust.panoptive.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Panoptive provides agentic systems that automate clinical development operations, including external data mapping, trial monitoring oversight, and quality‑assurance evidence assessment. The platform offers a shared clinical data foundation with built‑in source evidence, versioned workflows, and human review controls for pharma, biotech, and CRO teams. It integrates with existing study data sources while maintaining scoped access, zero data retention, and a Business Associate Agreement for security. Panoptive is operated by AgentHub Labs Inc.
image: https://panoptive.com/opengraph-image?515e2cc03b55b949
layout: provider
modified: '2026-12-23'
name: Panoptive
nav: Providers
network: true
overview: 'Panoptive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Development, AI Operations, Data Management, Quality Assurance, and Trial Monitoring.


  Panoptive''s developer surface includes changelog, support, and 17 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 12.1
      score: 34.9
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 38.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Panoptive Domain Security
  slug: panoptive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Panoptive Vulnerability Disclosure
  slug: panoptive-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Panoptive Trust Center
  slug: panoptive-trust-center
  summary_line: trust center published
slug: panoptive
tags:
- Clinical Development
- AI Operations
- Data Management
- Quality Assurance
- Trial Monitoring
- External Data Integration
website: https://panoptive.com
---
