---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: deepdna-ai Agentic Access
  operation_count: 6
  slug: deepdna-ai-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://deepdna.ai/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: Live. Public, curated, cited. No key, no personal data, nothing stored.
  name: deepdna-ai Knowledge API
  slug: deepdna-ai-knowledge-api
artifact_total: 26
common:
- group: design
  href: https://artifacts.apis.io/deepdna-ai/data-model/deepdna-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepdna-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/deepdna-ai/agentic-access/deepdna-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepdna-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/deepdna-ai/rules/deepdna-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/deepdna-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/deepdna-ai/vocabulary/deepdna-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepdna-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deepdna-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepdna-ai/errors/deepdna-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepdna-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepdna-ai/conformance/deepdna-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepdna-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deepdna-ai/llms/deepdna-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepdna-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/deepdna-ai/mcp/deepdna-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/deepdna-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deepdna-ai/mcp/deepdna-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deepdna-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/deepdna-ai/hosts/deepdna-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepdna-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepdna-ai/vendors/deepdna-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepdna-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepdna-ai/packages/deepdna-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/deepdna-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/deepdna-ai/packages/deepdna-ai-packages.yml
  title: ''
  type: Packages
  url: packages/deepdna-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://deepdna.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/deepdna-ai/security/deepdna-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepdna-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepdna.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://deepdna.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://deepdna.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://deepdna.ai/docs/
- group: operate
  title: ''
  type: Support
  url: https://deepdna.ai/privacy/
- group: company
  title: ''
  type: Blog
  url: https://deepdna.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alfonsoguv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepdna.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepdna.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/deepdna-ai/terms/deepdna-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepdna-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepdna-ai/privacy/deepdna-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepdna-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepdna-ai/eligibility/deepdna-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepdna-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepdna-ai/ai-preferences/deepdna-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepdna-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepdna-ai/data-license/deepdna-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepdna-ai-data-license.yml
created: '2026-10-30'
description: DeepDNA provides a free pharmacogenomics MCP (Machine-Readable Clinical) server for AI agents, offering curated, cited drug‑gene interaction knowledge from CPIC and DPWG guidelines. The service returns read‑only tools such as check_medications, lookup_drug_gene, lookup_gene, lookup_variant, and list_genes, each with source citations. No API key is required, and the platform supports integration with Claude, ChatGPT, Cursor, and VS Code. Data is sourced from public genomic databases and includes 16 genes and 83 drug‑gene pairs, with detailed references to guidelines, literature, and FDA labels.
image: https://deepdna.ai/og/home.png
json_schemas:
- name: Discovery
  property_count: 0
  slug: deepdna-ai-discovery
- name: GeneRef
  property_count: 0
  slug: deepdna-ai-gene-ref
- name: Gene
  property_count: 0
  slug: deepdna-ai-gene
- name: GeneSummary
  property_count: 0
  slug: deepdna-ai-gene-summary
- name: GetGenesResponse
  property_count: 2
  slug: deepdna-ai-get-genes-response
- name: GetGenesSymbolResponse
  property_count: 7
  slug: deepdna-ai-get-genes-symbol-response
- name: GetPgxGeneDrugResponse
  property_count: 5
  slug: deepdna-ai-get-pgx-gene-drug-response
- name: GetPgxGeneResponse
  property_count: 2
  slug: deepdna-ai-get-pgx-gene-response
- name: GetVariantsRsidResponse
  property_count: 11
  slug: deepdna-ai-get-variants-rsid-response
- name: Meta
  property_count: 0
  slug: deepdna-ai-meta
- name: PgxPair
  property_count: 0
  slug: deepdna-ai-pgx-pair
jsonld:
- class_count: 5
  name: Deepdna Ai Context
  property_count: 17
  slug: deepdna-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at deepdna.ai.
  name: deepdna-ai MCP Server
  slug: deepdna-ai-mcp-yml
modified: '2026-10-30'
name: deepdna-ai
nav: Providers
network: true
overview: 'deepdna-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Knowledge API. Tagged areas include Company, Pharmacogenomics, MCP, AI Agents, and Genomics.


  The deepdna-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  deepdna-ai''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: deepdna-ai Plans Pricing
  plan_count: 0
  slug: deepdna-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: deepdna-ai Rate Limits
  slug: deepdna-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: deepdna-ai API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: deepdna-ai-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 40.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.45
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/deepdna-ai/deepdna-ai-2026-11-03T130421.png
security:
- kind: authentication
  name: deepdna-ai Authentication
  slug: deepdna-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: deepdna-ai Domain Security
  slug: deepdna-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: gene-lookup
  slug: deepdna-ai-gene-lookup
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-gene-lookup.md
- name: get-gene
  slug: deepdna-ai-get-gene
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-get-gene.md
- name: get-pgx
  slug: deepdna-ai-get-pgx
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-get-pgx.md
- name: get-variant
  slug: deepdna-ai-get-variant
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-get-variant.md
- name: list-genes
  slug: deepdna-ai-list-genes
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-list-genes.md
- name: list-pgx
  slug: deepdna-ai-list-pgx
  url: https://artifacts.apis.io/deepdna-ai/skills/deepdna-ai-list-pgx.md
slug: deepdna-ai
tags:
- Company
- Pharmacogenomics
- MCP
- AI Agents
- Genomics
- Healthcare
website: https://deepdna.ai/
---
