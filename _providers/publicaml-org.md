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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 2
  name: PublicAML Agentic Access
  operation_count: 50
  slug: publicaml-org-agentic-access
  summary_line: 50 operations · 23 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Signed risk verdicts for on-chain consumers.
  name: PublicAML Attestation API
  slug: publicaml-org-attestation-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Clusters — an exchange rather than one of its addresses.
  name: PublicAML Entities API
  slug: publicaml-org-entities-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Counterparties and raw transfers.
  name: PublicAML Graph API
  slug: publicaml-org-graph-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: 'Live reads over one recorded incident: the attacker''s large outflows and the stolen / frozen / held totals.'
  name: PublicAML Incidents API
  slug: publicaml-org-incidents-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Taxonomy, coverage, health, changelog.
  name: PublicAML Reference API
  slug: publicaml-org-reference-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Risk-screen an address or a transaction.
  name: PublicAML Screening API
  slug: publicaml-org-screening-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Internal endpoints called by PublicAML's own services. Not for integrators.
  name: PublicAML Service API
  slug: publicaml-org-service-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Follow funds forwards to a cash-out or backwards to their source.
  name: PublicAML Tracing API
  slug: publicaml-org-tracing-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: 'Address monitoring: register a URL and addresses, receive signed events when an address''s facts change. HMAC required.'
  name: PublicAML Webhooks API
  slug: publicaml-org-webhooks-api
- baseURL: https://intelapi.publicaml.org
  baseurl_source: declared
  description: Contribute labels and incident reports. HMAC required.
  name: PublicAML Write API
  slug: publicaml-org-write-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/publicaml-org/capabilities/publicaml-org-capability-edges.yml
  title: PublicAML Business Capability Map
  type: CapabilityMap
  url: capabilities/publicaml-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publicaml-org/agentic-access/publicaml-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publicaml-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/publicaml-org/rules/publicaml-org-rules.yml
  title: ''
  type: Spectral
  url: rules/publicaml-org-rules.yml
- group: design
  href: https://artifacts.apis.io/publicaml-org/json-ld/publicaml-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publicaml-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/publicaml-org/vocabulary/publicaml-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publicaml-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/publicaml-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/publicaml-org/data-model/publicaml-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publicaml-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/publicaml-org/errors/publicaml-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publicaml-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publicaml-org/conformance/publicaml-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publicaml-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publicaml-org/llms/publicaml-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publicaml-org-llms.txt
- group: other
  href: https://artifacts.apis.io/publicaml-org/hosts/publicaml-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publicaml-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/publicaml-org/vendors/publicaml-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publicaml-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://publicaml.org/news/
- group: start
  title: ''
  type: Login
  url: https://publicaml.org/login/
- group: auth
  href: https://artifacts.apis.io/publicaml-org/authentication/publicaml-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publicaml-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/publicaml-org/security/publicaml-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publicaml-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publicaml.org/
- group: docs
  title: ''
  type: Documentation
  url: https://publicaml.org/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://publicaml.org/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://publicaml.org/mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publicaml.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publicaml.org/terms
created: '2026-11-22'
description: PublicAML is a non‑profit organization offering a free, no‑signup, no‑API‑key cryptocurrency AML/KYT screening service. It provides instant address and wallet risk checks against sanctions, scams, and tainted funds, aiming to protect users and the broader crypto ecosystem. The service is openly available, continuously updated, and supports multiple languages.
image: https://publicaml.org/og-image.png
json_schemas:
- name: ChainMaintenance
  property_count: 9
  slug: publicaml-org-chain-maintenance
- name: EnrichEntity
  property_count: 29
  slug: publicaml-org-enrich-entity
- name: IssuedFreeKey
  property_count: 12
  slug: publicaml-org-issued-free-key
- name: PropagationRebuild
  property_count: 4
  slug: publicaml-org-propagation-rebuild
- name: SolanaCoverage
  property_count: 11
  slug: publicaml-org-solana-coverage
jsonld:
- class_count: 13
  name: Publicaml Org Context
  property_count: 131
  slug: publicaml-org-context
layout: provider
modified: '2026-11-22'
name: PublicAML
nav: Providers
network: true
overview: 'PublicAML publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Attestation API, Entities API, Graph API, and 7 more. Tagged areas include Cryptocurrency, AML, Transaction Monitoring, Non-Profit, and Screening.


  The PublicAML catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PublicAML''s developer surface includes authentication, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: PublicAML API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: publicaml-org-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PublicAML Authentication
  slug: publicaml-org-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: PublicAML Domain Security
  slug: publicaml-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: publicaml-org-cluster-members-retrieval
  slug: publicaml-org-cluster-members-retrieval
  url: https://artifacts.apis.io/publicaml-org/skills/publicaml-org-cluster-members-retrieval.md
- name: publicaml-org-create-and-test-webhook
  slug: publicaml-org-create-and-test-webhook
  url: https://artifacts.apis.io/publicaml-org/skills/publicaml-org-create-and-test-webhook.md
- name: publicaml-org-screening
  slug: publicaml-org-screening
  url: https://artifacts.apis.io/publicaml-org/skills/publicaml-org-screening.md
- name: publicaml-org-write-labels
  slug: publicaml-org-write-labels
  url: https://artifacts.apis.io/publicaml-org/skills/publicaml-org-write-labels.md
slug: publicaml-org
tags:
- Cryptocurrency
- AML
- Transaction Monitoring
- Non-Profit
- Screening
website: https://publicaml.org/
---
