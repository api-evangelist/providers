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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platform API for reliability risk detection and developer tools.
  name: Revelara API
  slug: revelara-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/revelara-ai/changelog/revelara-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revelara-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://revelara.ai/security
- group: auth
  href: https://artifacts.apis.io/revelara-ai/security/revelara-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/revelara-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/revelara-ai/conformance/revelara-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revelara-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revelara-ai/llms/revelara-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revelara-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/revelara-ai/well-known/revelara-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revelara-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/revelara-ai/hosts/revelara-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revelara-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/revelara-ai/vendors/revelara-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revelara-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://revelara.ai/solutions/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://revelara.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/revelara-ai/security/revelara-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revelara-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revelara-ai/security/revelara-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revelara-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/revelara-ai/security/revelara-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revelara-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revelara.ai/
coverage:
  checked: '2026-11-23'
  detail: Developer portal provides product information but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications are publicly available.
  evidence:
  - status: 200
    url: https://revelara.ai/solutions/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Revelara provides a platform to catch reliability risks before code is committed. Their solutions include incident detection, risk correlation, STPA‑inspired hazard analysis, and developer tools such as the rvl CLI and MCP server. They target developers, SREs, and engineering leaders, offering open‑source scanners and integrations to improve code safety and compliance.
image: https://revelara.ai/images/brand/og-image.png
layout: provider
modified: '2026-11-23'
name: Revelara
nav: Providers
network: true
overview: 'Revelara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reliability, Developer Tools, SRE, Risk Management, and Artificial Intelligence.


  Revelara''s developer surface includes changelog and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revelara Domain Security
  slug: revelara-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Revelara Vulnerability Disclosure
  slug: revelara-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Revelara Trust Center
  slug: revelara-ai-trust-center
  summary_line: SOC 2, GDPR
slug: revelara-ai
tags:
- Reliability
- Developer Tools
- SRE
- Risk Management
- Artificial Intelligence
website: https://revelara.ai/
---
