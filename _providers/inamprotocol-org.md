---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The open reputation, verification, and economic-history layer for the agent economy.
  name: INAM Protocol Registry API
  slug: inam-protocol-registry-api
- baseURL: https://api.inamprotocol.org
  baseurl_source: declared
  description: 'INAM Protocol API as documented publicly: 49 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: INAM Protocol API
  slug: inamprotocol-org-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/inamprotocol-org/capabilities/inamprotocol-org-capability-edges.yml
  title: INAM Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/inamprotocol-org-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/inamprotocol-org/plans/inamprotocol-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inamprotocol-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inamprotocol-org/rules/inamprotocol-org-rules.yml
  title: ''
  type: Spectral
  url: rules/inamprotocol-org-rules.yml
- group: design
  href: https://artifacts.apis.io/inamprotocol-org/json-ld/inamprotocol-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inamprotocol-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/inamprotocol-org/vocabulary/inamprotocol-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inamprotocol-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inamprotocol-org/data-model/inamprotocol-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inamprotocol-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/inamprotocol-org/conformance/inamprotocol-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inamprotocol-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inamprotocol-org/llms/inamprotocol-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inamprotocol-org-llms.txt
- group: other
  href: https://artifacts.apis.io/inamprotocol-org/a2a/inamprotocol-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inamprotocol-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inamprotocol-org/well-known/inamprotocol-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inamprotocol-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/inamprotocol-org/hosts/inamprotocol-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inamprotocol-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/inamprotocol-org/vendors/inamprotocol-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inamprotocol-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/inamprotocol-org/packages/inamprotocol-org-packages.yml
  title: ''
  type: SDKs
  url: packages/inamprotocol-org-packages.yml
- group: build
  href: https://artifacts.apis.io/inamprotocol-org/packages/inamprotocol-org-packages.yml
  title: ''
  type: Packages
  url: packages/inamprotocol-org-packages.yml
- group: auth
  href: https://artifacts.apis.io/inamprotocol-org/security/inamprotocol-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inamprotocol-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inamprotocol.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inamprotocol.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inamprotocol.org/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://inamprotocol.org/quickstart
- group: company
  title: ''
  type: Blog
  url: https://inamprotocol.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inamprotocol
- group: commercial
  title: ''
  type: Pricing
  url: https://inamprotocol.org/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inamprotocol.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inamprotocol.org/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inamprotocol/inam-protocol
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inamprotocol.org/.well-known/agent-skills/index.json
created: '2026-11-12'
description: INAM Protocol provides tools to verify AI agents and x402 sellers before transactions. Using the npx inamprotocol command, developers can obtain PASS, CAUTION, or FAIL assessments based on ERC‑8004 standards, INAM receipts, and Web Bot Authentication. The service is open‑source, free, and integrates with popular package managers, offering a transparent trust layer for AI‑driven commerce.
image: https://inamprotocol.org/og.png
json_schemas:
- name: PostApiKeysRequest
  property_count: 1
  slug: inamprotocol-org-post-api-keys-request
- name: PostApiKeysResponse
  property_count: 4
  slug: inamprotocol-org-post-api-keys-response
jsonld:
- class_count: 2
  name: Inamprotocol Org Context
  property_count: 1
  slug: inamprotocol-org-context
layout: provider
modified: '2026-11-12'
name: INAM Protocol
nav: Providers
network: true
overview: 'INAM Protocol is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Verification, Open Source, and CLI.


  The INAM Protocol catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  INAM Protocol''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: INAM Protocol Plans Pricing
  plan_count: 1
  slug: inamprotocol-org-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: INAM Protocol API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: inamprotocol-org-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 43.5
    discoverability: 83.9
    operational_transparency: 4.8
  previous_composite: 34.3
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inamprotocol-org/inamprotocol-org-2026-12-08T220241.png
security:
- kind: domain-security
  name: INAM Protocol Domain Security
  slug: inamprotocol-org-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: inamprotocol-org
tags:
- Artificial Intelligence
- Security
- Verification
- Open Source
- CLI
website: https://inamprotocol.org/
---
