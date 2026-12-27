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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Workiva provides APIs for its cloud platform, documented at the developer portal. No machine‑readable contract was found.
  name: Workiva API
  slug: workiva-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.workiva.com/
- group: agent
  href: https://artifacts.apis.io/workiva/llms/workiva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workiva-llms.txt
- group: auth
  href: https://artifacts.apis.io/workiva/well-known/workiva-workiva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workiva-workiva-security.txt
- group: auth
  href: https://artifacts.apis.io/workiva/well-known/workiva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workiva-security.txt
- group: agent
  href: https://artifacts.apis.io/workiva/well-known/workiva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workiva-well-known.yml
- group: other
  href: https://artifacts.apis.io/workiva/hosts/workiva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workiva-hosts.yml
- group: other
  href: https://artifacts.apis.io/workiva/vendors/workiva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workiva-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.workiva.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workiva.com/
- group: auth
  title: ''
  type: Security
  url: https://www.workiva.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workiva.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.training.workiva.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.workiva.com/platform/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.workiva.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.workiva.com/
- group: auth
  href: https://artifacts.apis.io/workiva/security/workiva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workiva-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workiva/security/workiva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workiva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workiva/security/workiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workiva.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal provides documentation but no OpenAPI, AsyncAPI, GraphQL, or gRPC spec is publicly available.
  evidence:
  - status: 200
    url: https://developers.workiva.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Workiva provides a cloud platform that enables organizations to simplify complex reporting, compliance, and risk management processes. Their solutions integrate data, AI, and collaboration tools to help finance, audit, and sustainability teams create transparent, accurate reports and meet regulatory requirements. The platform supports data connectivity, workflow automation, and real‑time insights across enterprises.
layout: provider
modified: '2026-12-17'
name: Workiva
nav: Providers
network: true
overview: 'Workiva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Reporting, Compliance, and Finance.


  Workiva''s developer surface includes support, changelog, engineering blog, documentation, and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Workiva Domain Security
  slug: workiva-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Workiva Vulnerability Disclosure
  slug: workiva-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Workiva Trust Center
  slug: workiva-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR, CSA STAR
slug: workiva
tags:
- Company
- Cloud
- Reporting
- Compliance
- Finance
website: https://www.workiva.com
---
