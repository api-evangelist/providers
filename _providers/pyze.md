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
- description: API documentation for Pyze platform
  name: Pyze API
  slug: pyze-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/pyze/vendors/pyze-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pyze-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pyze.com/security
- group: design
  href: https://artifacts.apis.io/pyze/conformance/pyze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pyze-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pyze/llms/pyze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pyze-llms.txt
- group: other
  href: https://artifacts.apis.io/pyze/hosts/pyze-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pyze-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pyze.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pyze.com/
- group: auth
  title: ''
  type: Security
  url: https://pyze.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyze.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://pyze.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pyze.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pyze.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pyze
- group: auth
  href: https://artifacts.apis.io/pyze/security/pyze-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pyze-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pyze/security/pyze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pyze.com
coverage:
  checked: '2026-12-24'
  detail: Docs at https://docs.pyze.com/ provide API information but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://docs.pyze.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Pyze provides an Execution Intelligence Platform that records how work runs across enterprise applications and offers product lines such as Productivity Intelligence, Modernization Intelligence, SOP Intelligence, AI Discovery & Effectiveness, and Autonomous Agents. The platform captures real‑time user behavior, workflow patterns, and business rules to establish productivity baselines, identify automation opportunities, and measure AI ROI for enterprise customers.
image: https://www.pyze.com/images/og-default.png
layout: provider
modified: '2026-12-20'
name: Pyze
nav: Providers
network: true
overview: 'Pyze is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Execution-Intelligence, Artificial Intelligence, Analytics, and Platform.


  Pyze''s developer surface includes engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pyze Domain Security
  slug: pyze-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pyze Trust Center
  slug: pyze-trust-center
  summary_line: SOC 2, GDPR
slug: pyze
tags:
- Company
- Execution-Intelligence
- Artificial Intelligence
- Analytics
- Platform
website: https://pyze.com
---
