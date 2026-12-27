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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Blue Cap Technologies Agentic Access
  operation_count: 26
  slug: soundiq-io-agentic-access
  summary_line: 26 operations · 8 acting
api_count: 1
apis:
- baseURL: https://machine.soundiq.io
  baseurl_source: declared
  description: The Agent Wallets API from Blue Cap Technologies — 1 operation(s) for agent wallets.
  name: Blue Cap Technologies Agent Wallets API
  slug: soundiq-io-agent-wallets-api
- baseURL: https://machine.soundiq.io
  baseurl_source: declared
  description: The Mcp API from Blue Cap Technologies — 1 operation(s) for mcp.
  name: Blue Cap Technologies MCP API
  slug: soundiq-io-mcp-api
- baseURL: https://machine.soundiq.io
  baseurl_source: declared
  description: The Mpp API from Blue Cap Technologies — 3 operation(s) for mpp.
  name: Blue Cap Technologies Mpp API
  slug: soundiq-io-mpp-api
- baseURL: https://machine.soundiq.io
  baseurl_source: declared
  description: The Storefront API from Blue Cap Technologies — 19 operation(s) for storefront.
  name: Blue Cap Technologies Storefront API
  slug: soundiq-io-storefront-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/soundiq-io/capabilities/soundiq-io-capability-edges.yml
  title: Blue Cap Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/soundiq-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soundiq-io/agentic-access/soundiq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soundiq-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/soundiq-io/rules/soundiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/soundiq-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/soundiq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soundiq-io/conventions/soundiq-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/soundiq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/soundiq-io/conventions/soundiq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soundiq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/soundiq-io/errors/soundiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soundiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soundiq-io/conformance/soundiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundiq-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/soundiq-io/hosts/soundiq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soundiq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/soundiq-io/vendors/soundiq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soundiq-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soundiq-io/security/soundiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundiq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soundiq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://soundiq.io/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://soundiq.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundiq.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundiq.io/terms
created: '2026-11-25'
description: Blue Cap Technologies, operated by SoundIQ LTD, provides infrastructure for AI governance, provenance, assurance, and machine commerce. It enables accountable autonomous systems by offering evidence-backed verification, control mechanisms, and verifiable machine transactions, helping organisations manage AI accountability and operational transparency.
image: https://soundiq.io/opengraph-image.png
layout: provider
modified: '2026-11-25'
name: Blue Cap Technologies
nav: Providers
network: true
overview: 'Blue Cap Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent Wallets API, MCP API, Mpp API, and 1 more. Tagged areas include Artificial Intelligence, Governance, Accountability, Machine Commerce, and Evidence.


  The Blue Cap Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Blue Cap Technologies'' developer surface includes documentation, getting-started guide, and 14 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Blue Cap Technologies API Rules
  rule_count: 28
  severity_counts:
    error: 24
    hint: 0
    info: 3
    warn: 1
  slug: soundiq-io-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 44.5
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Blue Cap Technologies Domain Security
  slug: soundiq-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: soundiq-io-provision-agent-wallet
  slug: soundiq-io-provision-agent-wallet
  url: https://artifacts.apis.io/soundiq-io/skills/soundiq-io-provision-agent-wallet.md
slug: soundiq-io
tags:
- Artificial Intelligence
- Governance
- Accountability
- Machine Commerce
- Evidence
website: https://soundiq.io/
---
