---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Torque Agentic Access
  operation_count: 54
  slug: torque-fi-agentic-access
  summary_line: 54 operations · 24 acting
api_count: 1
apis:
- description: Versioned Platform API for Torque Intelligence (READ), Assistant (DECIDE), and wallet execution (EXECUTE).
  name: Torque API v1
  slug: torque-api-v1
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: The Accounts API from Torque — 7 operation(s) for accounts.
  name: Torque Accounts API
  slug: torque-fi-accounts-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: The Capabilities API from Torque — 2 operation(s) for capabilities.
  name: Torque Capabilities API
  slug: torque-fi-capabilities-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: The Connect API from Torque — 6 operation(s) for connect.
  name: Torque Connect API
  slug: torque-fi-connect-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: Assistant chat
  name: Torque Decide API
  slug: torque-fi-decide-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: Unsigned wallet action builders
  name: Torque Execute API
  slug: torque-fi-execute-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: The Health API from Torque — 1 operation(s) for health.
  name: Torque Health API
  slug: torque-fi-health-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: READ — feed, views, datasets, markets
  name: Torque Intelligence API
  slug: torque-fi-intelligence-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: Agent storefront — Streamable HTTP JSON-RPC at POST /api/mcp
  name: Torque MCP API
  slug: torque-fi-mcp-api
- baseURL: https://app.torque.fi
  baseurl_source: declared
  description: The Read API from Torque — 1 operation(s) for read.
  name: Torque Read API
  slug: torque-fi-read-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/torque-fi/capabilities/torque-fi-capability-edges.yml
  title: Torque Business Capability Map
  type: CapabilityMap
  url: capabilities/torque-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/torque-fi/agentic-access/torque-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/torque-fi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/torque-fi/plans/torque-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torque-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/rules/torque-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/torque-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/json-ld/torque-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/torque-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/torque-fi/vocabulary/torque-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/torque-fi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/torque-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/data-model/torque-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/torque-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/conventions/torque-fi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/torque-fi-conventions.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/conventions/torque-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/torque-fi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/torque-fi/authentication/torque-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/torque-fi-authentication.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/errors/torque-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/torque-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/torque-fi/conformance/torque-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/torque-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/torque-fi/llms/torque-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torque-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/torque-fi/mcp/torque-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/torque-fi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/torque-fi/well-known/torque-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torque-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/torque-fi/hosts/torque-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torque-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/torque-fi/vendors/torque-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/torque-fi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.torque.fi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.torque.fi/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.torque.fi/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.torque.fi/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.torque.fi/reference/api-catalog
- group: auth
  href: https://artifacts.apis.io/torque-fi/security/torque-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torque-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torque.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.torque.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.torque.fi/
created: '2026-11-26'
description: Torque is a global technology company that primarily develops a non-custodial digital wallet. It provides balances, execution, and settlement in one interface for individuals and businesses, aiming to make financial actions faster, smarter, and unified.
image: https://www.torque.fi/seo-thumbnail.png
jsonld:
- class_count: 47
  name: Torque Fi Context
  property_count: 161
  slug: torque-fi-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.torque.fi.
  name: Torque MCP Server
  slug: torque-fi-mcp-yml
modified: '2026-11-26'
name: Torque
nav: Providers
network: true
overview: 'Torque publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Capabilities API, Connect API, and 7 more. Tagged areas include Fintech, Digital Wallet, Non-custodial, and Payments.


  The Torque catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Torque''s developer surface includes authentication, engineering blog, getting-started guide, API reference, documentation, and 22 more developer resources.'
plans:
- name: Torque Plans Pricing
  plan_count: 3
  slug: torque-fi-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Torque API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 11
  slug: torque-fi-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 57.4
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Torque Authentication
  slug: torque-fi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Torque Domain Security
  slug: torque-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: torque-fi
tags:
- Fintech
- Digital Wallet
- Non-custodial
- Payments
website: https://torque.fi/
---
