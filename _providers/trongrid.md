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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TronGrid Agentic Access
  operation_count: 18
  slug: trongrid-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Accounts API from TronGrid — 5 operation(s) for accounts.
  name: TronGrid Accounts API
  slug: trongrid-accounts-api
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Assets API from TronGrid — 3 operation(s) for assets.
  name: TronGrid Assets API
  slug: trongrid-assets-api
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Blocks API from TronGrid — 3 operation(s) for blocks.
  name: TronGrid Blocks API
  slug: trongrid-blocks-api
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Contracts API from TronGrid — 4 operation(s) for contracts.
  name: TronGrid Contracts API
  slug: trongrid-contracts-api
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Transactions API from TronGrid — 2 operation(s) for transactions.
  name: TronGrid Transactions API
  slug: trongrid-transactions-api
- baseURL: https://api.shasta.trongrid.io
  baseurl_source: declared
  description: The Trc20 API from TronGrid — 1 operation(s) for trc20.
  name: TronGrid Trc20 API
  slug: trongrid-trc20-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/trongrid/capabilities/trongrid-capability-edges.yml
  title: TronGrid Business Capability Map
  type: CapabilityMap
  url: capabilities/trongrid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trongrid/agentic-access/trongrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trongrid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trongrid/rules/trongrid-rules.yml
  title: ''
  type: Spectral
  url: rules/trongrid-rules.yml
- group: design
  href: https://artifacts.apis.io/trongrid/json-ld/trongrid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trongrid-context.jsonld
- group: design
  href: https://artifacts.apis.io/trongrid/vocabulary/trongrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trongrid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trongrid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trongrid/data-model/trongrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trongrid-data-model.yml
- group: design
  href: https://artifacts.apis.io/trongrid/errors/trongrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trongrid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trongrid/conformance/trongrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trongrid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trongrid/llms/trongrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trongrid-llms.txt
- group: other
  href: https://artifacts.apis.io/trongrid/hosts/trongrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trongrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/trongrid/vendors/trongrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trongrid-vendors.yml
- group: build
  href: https://artifacts.apis.io/trongrid/packages/trongrid-packages.yml
  title: ''
  type: SDKs
  url: packages/trongrid-packages.yml
- group: build
  href: https://artifacts.apis.io/trongrid/packages/trongrid-packages.yml
  title: ''
  type: Packages
  url: packages/trongrid-packages.yml
- group: auth
  href: https://artifacts.apis.io/trongrid/security/trongrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trongrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trongrid.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trongrid.io/documents
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trongrid.io/price
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trongrid.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trongrid.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.trongrid.io/help
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trongrid.io/login
created: '2026-11-16'
description: TronGrid provides blockchain API services for the Tron network, offering developers access to full node data, smart contract interactions, and real‑time event streams. The platform includes multiple environments such as Nile and Shasta for testing, comprehensive documentation, pricing plans, and community support via Discord. It aims to simplify building decentralized applications on Tron by delivering reliable, scalable infrastructure and developer tools.
json_schemas:
- name: Meta
  property_count: 4
  slug: trongrid-meta
jsonld:
- class_count: 1
  name: Trongrid Context
  property_count: 4
  slug: trongrid-context
layout: provider
modified: '2026-11-16'
name: TronGrid
nav: Providers
network: true
overview: 'TronGrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Assets API, Blocks API, and 3 more. Tagged areas include Blockchain, Developer Tools, Decentralized Applications, TRON, and BTTC.


  The TronGrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TronGrid''s developer surface includes documentation, pricing, support, getting-started guide, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: TronGrid API Rules
  rule_count: 41
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 4
  slug: trongrid-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 26.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 13.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: TronGrid Domain Security
  slug: trongrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trongrid
tags:
- Blockchain
- Developer Tools
- Decentralized Applications
- TRON
- BTTC
website: https://www.trongrid.io/
---
