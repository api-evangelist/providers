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
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/402mcp-org/changelog/402mcp-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/402mcp-org-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://402mcp.org/support
- group: agent
  href: https://artifacts.apis.io/402mcp-org/llms/402mcp-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/402mcp-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/402mcp-org/well-known/402mcp-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/402mcp-org-security.txt
- group: agent
  href: https://artifacts.apis.io/402mcp-org/well-known/402mcp-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/402mcp-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/402mcp-org/hosts/402mcp-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/402mcp-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/402mcp-org/vendors/402mcp-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/402mcp-org-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://402mcp.org/changelog
- group: auth
  href: https://artifacts.apis.io/402mcp-org/security/402mcp-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/402mcp-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/402mcp-org/security/402mcp-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/402mcp-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://402mcp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://402mcp.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://402mcp.org/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://402mcp.org/docs#overview
- group: operate
  title: ''
  type: Support
  url: https://402mcp.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://402mcp.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://402mcp.org/terms
- group: commercial
  href: https://artifacts.apis.io/402mcp-org/terms/402mcp-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/402mcp-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/402mcp-org/privacy/402mcp-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/402mcp-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/402mcp-org/eligibility/402mcp-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/402mcp-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/402mcp-org/data-license/402mcp-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/402mcp-org-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://402mcp.org/.well-known/agent-skills/index.json
created: '2026-10-31'
description: 402MCP.org is the open registry for agentic commerce and HTTP 402 payment solutions. It provides a platform where autonomous AI agents can discover, compare, and integrate self‑custodial payment rails. The site lists solutions, offers documentation, an llms.txt index, and exposes an OpenAPI specification for its MCP API, enabling developers to build and interact with payment endpoints designed for AI-driven transactions.
image: https://402mcp.org/opengraph-image?f5c9602404da22af
layout: provider
modified: '2026-10-31'
name: 402MCP.org
nav: Providers
network: true
overview: '402MCP.org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Artificial Intelligence, Agents, Registry, and OpenAPI.


  402MCP.org''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 17 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 19.5
      score: 18.7
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/402mcp-org/402mcp-org-2026-12-08T090619.png
security:
- kind: domain-security
  name: 402MCP.org Domain Security
  slug: 402mcp-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 402MCP.org Vulnerability Disclosure
  slug: 402mcp-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 402mcp-org
tags:
- Payments
- Artificial Intelligence
- Agents
- Registry
- OpenAPI
website: https://402mcp.org/
---
