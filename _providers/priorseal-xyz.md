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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PriorSeal Agentic Access
  operation_count: 27
  slug: priorseal-xyz-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 1
apis:
- description: The Agent Credit Packs API from PriorSeal — 2 operation(s) for agent credit packs.
  name: PriorSeal Agent Credit Packs API
  slug: priorseal-xyz-agent-credit-packs-api
- description: The Archive API from PriorSeal — 3 operation(s) for archive.
  name: PriorSeal Archive API
  slug: priorseal-xyz-archive-api
- description: The Authorizations API from PriorSeal — 4 operation(s) for authorizations.
  name: PriorSeal Authorizations API
  slug: priorseal-xyz-authorizations-api
- description: The Capabilities API from PriorSeal — 1 operation(s) for capabilities.
  name: PriorSeal Capabilities API
  slug: priorseal-xyz-capabilities-api
- description: The Evidence API from PriorSeal — 2 operation(s) for evidence.
  name: PriorSeal Evidence API
  slug: priorseal-xyz-evidence-api
- description: The Executions API from PriorSeal — 1 operation(s) for executions.
  name: PriorSeal Executions API
  slug: priorseal-xyz-executions-api
- description: The Health API from PriorSeal — 2 operation(s) for health.
  name: PriorSeal Health API
  slug: priorseal-xyz-health-api
- description: The Integration Readiness API from PriorSeal — 2 operation(s) for integration readiness.
  name: PriorSeal Integration Readiness API
  slug: priorseal-xyz-integration-readiness-api
- description: The Intents API from PriorSeal — 1 operation(s) for intents.
  name: PriorSeal Intents API
  slug: priorseal-xyz-intents-api
- description: The Observation Jobs API from PriorSeal — 1 operation(s) for observation jobs.
  name: PriorSeal Observation Jobs API
  slug: priorseal-xyz-observation-jobs-api
- description: The Receipts API from PriorSeal — 3 operation(s) for receipts.
  name: PriorSeal Receipts API
  slug: priorseal-xyz-receipts-api
- description: The Version API from PriorSeal — 1 operation(s) for version.
  name: PriorSeal Version API
  slug: priorseal-xyz-version-api
- description: The .well Known API from PriorSeal — 3 operation(s) for .well known.
  name: PriorSeal .well Known API
  slug: priorseal-xyz-well-known-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/priorseal-xyz/capabilities/priorseal-xyz-capability-edges.yml
  title: PriorSeal Business Capability Map
  type: CapabilityMap
  url: capabilities/priorseal-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/priorseal-xyz/agentic-access/priorseal-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/priorseal-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/priorseal-xyz/rules/priorseal-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/priorseal-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/priorseal-xyz/errors/priorseal-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/priorseal-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/priorseal-xyz/conformance/priorseal-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/priorseal-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/priorseal-xyz/hosts/priorseal-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/priorseal-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/priorseal-xyz/vendors/priorseal-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/priorseal-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/priorseal-xyz/security/priorseal-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priorseal-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://priorseal.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://priorseal.xyz/integrations/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://priorseal.xyz/privacy
created: '2026-11-16'
description: PriorSeal provides a Verified Action service that proves an on‑chain Agent‑involved EVM or Solana transaction was explicitly authorized before execution and remained within its approved boundaries. The platform enables developers to integrate tamper‑proof authorization proofs into decentralized applications, enhancing security and compliance for blockchain agents.
layout: provider
modified: '2026-11-16'
name: PriorSeal
nav: Providers
network: true
overview: 'PriorSeal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Credit Packs API, Archive API, Authorizations API, and 10 more. Tagged areas include Company, Blockchain, Security, Verification, and Decentralized.


  The PriorSeal catalog on APIs.io includes 1 Spectral governance ruleset.


  PriorSeal''s developer surface includes documentation and 10 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: PriorSeal API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: priorseal-xyz-rules
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 35.9
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PriorSeal Domain Security
  slug: priorseal-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: priorseal-xyz
tags:
- Company
- Blockchain
- Security
- Verification
- Decentralized
website: https://priorseal.xyz
---
