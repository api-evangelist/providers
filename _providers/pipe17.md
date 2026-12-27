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
  band: agent-ready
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
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-v3.pipe17.com
  baseurl_source: declared
  description: Pipe17 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Pipe17 API
  slug: pipe17-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/pipe17/vendors/pipe17-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pipe17-vendors.yml
- group: design
  href: https://artifacts.apis.io/pipe17/rules/pipe17-rules.yml
  title: ''
  type: Spectral
  url: rules/pipe17-rules.yml
- group: design
  href: https://artifacts.apis.io/pipe17/vocabulary/pipe17-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipe17-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://pipe17.com/data-privacy-and-security/
- group: design
  href: https://artifacts.apis.io/pipe17/conformance/pipe17-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipe17-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipe17/llms/pipe17-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipe17-llms.txt
- group: auth
  href: https://artifacts.apis.io/pipe17/well-known/pipe17-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pipe17-security.txt
- group: agent
  href: https://artifacts.apis.io/pipe17/well-known/pipe17-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipe17-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipe17/hosts/pipe17-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipe17-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipe17.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.pipe17.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pipe17.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipe17.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pipe17.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://pipe17.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://pipe17.com/customer/radial-3pl-onboarding-18-weeks-to-1-week/
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.pipe17.com/
- group: auth
  href: https://artifacts.apis.io/pipe17/security/pipe17-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pipe17-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pipe17/security/pipe17-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipe17-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipe17/security/pipe17-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipe17-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipe17.com/
coverage:
  checked: '2026-12-19'
  detail: The provider's documentation pages are client-side rendered SPAs, preventing machine-readable extraction of contracts.
  evidence:
  - status: 200
    url: https://pipe17.com/learn/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-19'
description: Pipe17 provides a connected order management system (OMS) for enterprise brands and third‑party logistics providers. It offers order management, inventory visibility, product sync, exception resolution, returns management, and AI‑driven routing through a unified Commerce 360 Data Model. The platform includes pre‑configured connectors, an API, EDI trading partner network, and AI tools like Pippen and MCP Server, enabling brands to launch new channels quickly and reduce operational costs.
image: https://pipe17.com/wp-content/uploads/2026/10/pipe17-connected-oms.png
layout: provider
modified: '2026-12-19'
name: Pipe17
nav: Providers
network: true
overview: 'Pipe17 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Order Management, Inventory Visibility, 3PL, Enterprise Brands, and Connectors.


  The Pipe17 catalog on APIs.io includes 1 Spectral governance ruleset.


  Pipe17''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Pipe17 API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: pipe17-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 29.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pipe17 Domain Security
  slug: pipe17-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pipe17 Vulnerability Disclosure
  slug: pipe17-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pipe17 Trust Center
  slug: pipe17-trust-center
  summary_line: trust center published
slug: pipe17
tags:
- Order Management
- Inventory Visibility
- 3PL
- Enterprise Brands
- Connectors
- Artificial Intelligence
- Distributed Order Management
website: https://pipe17.com/
---
