---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: quarter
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fluree Memory API provides access to the Fluree Memory database for storing and querying AI-ready data.
  name: Fluree Memory API
  slug: fluree-memory-api
- description: Fluree API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Fluree API
  slug: fluree-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/fluree/plans/fluree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluree-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluree/rules/fluree-rules.yml
  title: ''
  type: Spectral
  url: rules/fluree-rules.yml
- group: design
  href: https://artifacts.apis.io/fluree/json-ld/fluree-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluree-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluree/vocabulary/fluree-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluree-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluree/data-model/fluree-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluree-data-model.yml
- group: build
  href: https://artifacts.apis.io/fluree/cli/fluree-cli.yml
  title: ''
  type: CLI
  url: cli/fluree-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flur.ee/security
- group: auth
  href: https://artifacts.apis.io/fluree/authentication/fluree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluree-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluree/conformance/fluree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluree-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluree/llms/fluree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluree-llms.txt
- group: other
  href: https://artifacts.apis.io/fluree/hosts/fluree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluree-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluree/vendors/fluree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluree-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluree/packages/fluree-packages.yml
  title: ''
  type: SDKs
  url: packages/fluree-packages.yml
- group: build
  href: https://artifacts.apis.io/fluree/packages/fluree-packages.yml
  title: ''
  type: Packages
  url: packages/fluree-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flur.ee/terms
- group: auth
  title: ''
  type: Security
  url: https://flur.ee/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flur.ee/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flur.ee/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://flur.ee/solutions/media
- group: other
  title: ''
  type: Leadership
  url: https://flur.ee/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluree
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/fluree/db/releases
- group: company
  title: ''
  type: Blog
  url: https://labs.flur.ee/blog
- group: docs
  title: ''
  type: APIReference
  url: https://labs.flur.ee/docs/memory/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://labs.flur.ee/llms-full/db-getting-started.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developers.flur.ee/
- group: auth
  href: https://artifacts.apis.io/fluree/security/fluree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fluree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fluree/security/fluree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flur.ee/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fluree/claude-plugins
created: '2026-12-01'
description: Fluree provides an enterprise AI context layer that enables trustworthy, governed, and traceable data for AI applications. Their platform offers a verifiable knowledge graph database, AI-ready data solutions, and tools for building golden records, conversational analytics, and domain-specific AI agents. Fluree focuses on data integrity, security, and compliance, helping businesses deploy AI with confidence across industries such as finance, pharma, media, and government.
image: https://flur.ee/og-image.jpg
json_schemas:
- name: GetMergePreviewLedgernameResponse
  property_count: 8
  slug: fluree-get-merge-preview-ledgername-response
- name: PostDeltaR2RmlGenerateRequest
  property_count: 6
  slug: fluree-post-delta-r2-rml-generate-request
- name: PostIcebergCatalogVerifyResponse
  property_count: 9
  slug: fluree-post-iceberg-catalog-verify-response
- name: PostImportUploadRequest
  property_count: 8
  slug: fluree-post-import-upload-request
- name: PostPackLedgerRequest
  property_count: 7
  slug: fluree-post-pack-ledger-request
- name: PostRebaseResponse
  property_count: 9
  slug: fluree-post-rebase-response
jsonld:
- class_count: 120
  name: Fluree Context
  property_count: 166
  slug: fluree-context
layout: provider
modified: '2026-12-01'
name: Fluree
nav: Providers
network: true
overview: 'Fluree is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Graph, Data Integrity, and Enterprise.


  The Fluree catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluree''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Fluree Plans Pricing
  plan_count: 3
  slug: fluree-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Fluree API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 4
  slug: fluree-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.1
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluree/fluree-2026-12-08T210133.png
security:
- kind: authentication
  name: Fluree Authentication
  slug: fluree-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fluree Domain Security
  slug: fluree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fluree Trust Center
  slug: fluree-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: fluree
tags:
- Company
- Artificial Intelligence
- Knowledge Graph
- Data Integrity
- Enterprise
website: https://flur.ee/
---
