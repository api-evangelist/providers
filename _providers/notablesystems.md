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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Notablesystems platform (AI‑powered automation for DME/HME).
  name: Notablesystems API
  slug: notablesystems-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.notablesystems.com/
- group: agent
  href: https://artifacts.apis.io/notablesystems/well-known/notablesystems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notablesystems-well-known.yml
- group: other
  href: https://artifacts.apis.io/notablesystems/hosts/notablesystems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notablesystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/notablesystems/vendors/notablesystems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notablesystems-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notablesystems.com/client-setup
- group: auth
  title: ''
  type: Security
  url: https://www.notablesystems.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notablesystems.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notablesystems
- group: auth
  href: https://artifacts.apis.io/notablesystems/security/notablesystems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notablesystems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/notablesystems/security/notablesystems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notablesystems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notablesystems/security/notablesystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notablesystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.notablesystems.com
coverage:
  checked: '2026-12-17'
  detail: OpenAPI endpoint https://api.notablesystems.com/openapi.json returns 403, indicating authentication required.
  evidence:
  - status: 403
    url: https://api.notablesystems.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Notable Systems provides AI‑powered automation solutions for durable medical equipment (DME) and home medical equipment (HME) providers. Their platform extracts data from complex paperwork, verifies claim accuracy, and streamlines revenue‑cycle management, reducing manual effort and denial rates. The company serves enterprise‑scale clients such as Apria and Enovis, offering customizable pricing, HIPAA compliance, SOC 2 Type II certification, and a suite of tools including intake management, claims processing, and AI transformation programs. Their mission is to simplify complex documentation workflows, allowing healthcare teams to focus on meaningful work rather than manual data entry.
layout: provider
modified: '2026-12-17'
name: Notablesystems
nav: Providers
network: true
overview: Notablesystems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Automation, and DME.
random_paper: 13
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notablesystems Domain Security
  slug: notablesystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Notablesystems Vulnerability Disclosure
  slug: notablesystems-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Notablesystems Trust Center
  slug: notablesystems-trust-center
  summary_line: SOC 2, HIPAA
slug: notablesystems
tags:
- Company
- Artificial Intelligence
- Healthcare
- Automation
- DME
website: https://www.notablesystems.com
---
