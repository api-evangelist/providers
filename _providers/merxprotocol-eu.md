---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Merx Agentic Access
  operation_count: 4
  slug: merxprotocol-eu-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.merxprotocol.eu
  baseurl_source: declared
  description: The Company API from Merx — 1 operation(s) for company.
  name: Merx Company API
  slug: merxprotocol-eu-company-api
- baseURL: https://api.merxprotocol.eu
  baseurl_source: declared
  description: The Discovery API from Merx — 1 operation(s) for discovery.
  name: Merx Discovery API
  slug: merxprotocol-eu-discovery-api
- baseURL: https://api.merxprotocol.eu
  baseurl_source: declared
  description: The Legal API from Merx — 1 operation(s) for legal.
  name: Merx Legal API
  slug: merxprotocol-eu-legal-api
- baseURL: https://api.merxprotocol.eu
  baseurl_source: declared
  description: The VAT API from Merx — 1 operation(s) for vat.
  name: Merx VAT API
  slug: merxprotocol-eu-vat-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/merxprotocol-eu/capabilities/merxprotocol-eu-capability-edges.yml
  title: Merx Business Capability Map
  type: CapabilityMap
  url: capabilities/merxprotocol-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merxprotocol-eu/agentic-access/merxprotocol-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merxprotocol-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/merxprotocol-eu/rules/merxprotocol-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/merxprotocol-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/merxprotocol-eu/vocabulary/merxprotocol-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/merxprotocol-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/merxprotocol-eu/errors/merxprotocol-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merxprotocol-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merxprotocol-eu/conformance/merxprotocol-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merxprotocol-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/merxprotocol-eu/llms/merxprotocol-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merxprotocol-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/merxprotocol-eu/hosts/merxprotocol-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merxprotocol-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/merxprotocol-eu/vendors/merxprotocol-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merxprotocol-eu-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://merxprotocol.eu/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merxprotocol.eu/privacy
- group: auth
  href: https://artifacts.apis.io/merxprotocol-eu/authentication/merxprotocol-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merxprotocol-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/merxprotocol-eu/security/merxprotocol-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merxprotocol-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merxprotocol.eu/
created: '2026-11-18'
description: Merx provides an agentic commerce layer for Europe, enabling AI agents to discover, call, and pay for services instantly. Their platform connects services with AI agents, offering a unified API that abstracts integration complexities, supports real‑time transactions, and aims to make European digital services visible to the growing AI ecosystem.
layout: provider
modified: '2026-11-18'
name: Merx
nav: Providers
network: true
overview: 'Merx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company API, Discovery API, Legal API, and 1 more. Tagged areas include Payments, Agentic Commerce, European Services, and Directory.


  The Merx catalog on APIs.io includes 1 Spectral governance ruleset.


  Merx''s developer surface includes signup flow, authentication, and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Merx API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: merxprotocol-eu-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/merxprotocol-eu/merxprotocol-eu-2026-12-08T230835.png
security:
- kind: authentication
  name: Merx Authentication
  slug: merxprotocol-eu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Merx Domain Security
  slug: merxprotocol-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merxprotocol-eu
tags:
- Payments
- Agentic Commerce
- European Services
- Directory
website: https://merxprotocol.eu/
---
