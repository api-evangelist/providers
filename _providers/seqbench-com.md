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
  band: agent-ready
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 144
  human_in_the_loop: 1
  name: SeqBench Agentic Access
  operation_count: 159
  slug: seqbench-com-agentic-access
  summary_line: 159 operations · 144 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Pairwise and multiple sequence alignment, variant comparison.
  name: SeqBench Alignment & variants API
  slug: seqbench-com-alignment-variants-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Sequence search, reporting and higher-level analysis.
  name: SeqBench Analysis API
  slug: seqbench-com-analysis-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Run one tool over many records, or chain tools into a pipeline.
  name: SeqBench Batch & workflow API
  slug: seqbench-com-batch-workflow-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Codon optimization and codon adaptation index (CAI).
  name: SeqBench Codon usage API
  slug: seqbench-com-codon-usage-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Guide RNA (gRNA) design, off-target checks, HDR donor design.
  name: SeqBench CRISPR API
  slug: seqbench-com-crispr-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Restriction sites and digests, Gibson / Golden Gate / restriction cloning, virtual gel.
  name: SeqBench Enzymes & cloning API
  slug: seqbench-com-enzymes-cloning-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Parse and convert FASTA, GenBank, Sanger traces and sequence files.
  name: SeqBench Files & formats API
  slug: seqbench-com-files-formats-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Discovery — list tools and their schemas.
  name: SeqBench Index API
  slug: seqbench-com-index-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Primer and oligo design, melting temperature, in-silico PCR, dimers.
  name: SeqBench Primers & oligos API
  slug: seqbench-com-primers-oligos-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Protein properties, hydrophobicity, protease digestion, annotation.
  name: SeqBench Proteins & peptides API
  slug: seqbench-com-proteins-peptides-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Reverse complement, GC content, formatting and core sequence utilities.
  name: SeqBench Sequence API
  slug: seqbench-com-sequence-api
- baseURL: https://seqbench.com/api/v1
  baseurl_source: declared
  description: Translate DNA/RNA, find open reading frames, reverse-translate.
  name: SeqBench Translation & ORFs API
  slug: seqbench-com-translation-orfs-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/seqbench-com/agentic-access/seqbench-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seqbench-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/seqbench-com/rules/seqbench-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seqbench-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seqbench-com/json-ld/seqbench-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seqbench-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/seqbench-com/vocabulary/seqbench-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seqbench-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/seqbench-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seqbench-com/data-model/seqbench-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seqbench-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/seqbench-com/errors/seqbench-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seqbench-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seqbench-com/conformance/seqbench-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seqbench-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seqbench-com/llms/seqbench-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seqbench-com-llms.txt
- group: other
  href: https://artifacts.apis.io/seqbench-com/hosts/seqbench-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seqbench-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seqbench.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seqbench.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://seqbench.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://seqbench.com/reference
- group: auth
  href: https://artifacts.apis.io/seqbench-com/security/seqbench-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seqbench-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seqbench.com/
created: '2026-11-24'
description: SeqBench provides web‑based tools for molecular biology sequence design, analysis, and verification. Users can design primers, CRISPR guides, plasmid maps, and perform alignment, cloning simulation, and protein analysis directly in the browser. The platform offers batch processing, codon optimization, and various calculators for DNA/RNA work, targeting researchers and biotech labs seeking cloud‑based sequence workflows without installing software.
image: https://seqbench.com/opengraph-image?4ddc5a6bbfd4276f
json_schemas:
- name: BatchRequest
  property_count: 3
  slug: seqbench-com-batch-request
- name: BatchResult
  property_count: 8
  slug: seqbench-com-batch-result
- name: SuccessResponse
  property_count: 5
  slug: seqbench-com-success-response
- name: WorkflowRequest
  property_count: 2
  slug: seqbench-com-workflow-request
- name: WorkflowResult
  property_count: 8
  slug: seqbench-com-workflow-result
jsonld:
- class_count: 12
  name: Seqbench Com Context
  property_count: 33
  slug: seqbench-com-context
layout: provider
modified: '2026-11-24'
name: SeqBench
nav: Providers
network: true
overview: 'SeqBench publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alignment & variants API, Analysis API, Batch & workflow API, and 9 more. Tagged areas include Bioinformatics, Molecular Biology, Sequence Analysis, Cloud Tools, and Research.


  The SeqBench catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeqBench''s developer surface includes documentation, API reference, and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SeqBench API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 8
  slug: seqbench-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SeqBench Domain Security
  slug: seqbench-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: seqbench-com-gc-analysis
  slug: seqbench-com-gc-analysis
  url: https://artifacts.apis.io/seqbench-com/skills/seqbench-com-gc-analysis.md
- name: seqbench-com-run-batch
  slug: seqbench-com-run-batch
  url: https://artifacts.apis.io/seqbench-com/skills/seqbench-com-run-batch.md
slug: seqbench-com
tags:
- Bioinformatics
- Molecular Biology
- Sequence Analysis
- Cloud Tools
- Research
website: https://seqbench.com/
---
