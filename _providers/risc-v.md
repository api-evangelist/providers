---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The canonical RISC-V Instruction Set Architecture specifications including the Unprivileged ISA (RV32I/RV64I base integer instructions) and Privileged Architecture specification. Freely available as r
  name: RISC-V ISA Specifications
  slug: isa-specifications
- description: Documentation of the RISC-V C API including calling conventions, ABI specifications, compiler intrinsics, and architectural extension interfaces for C/C++ development targeting RISC-V processors.
  name: RISC-V C API Documentation
  slug: c-api-documentation
- description: 'Supporting technical standards that do not add new instructions or modify the RISC-V ISA but help develop the ecosystem, including platform specifications, debug specifications, trace specifications, '
  name: RISC-V Non-ISA Specifications
  slug: non-isa-specifications
- description: Spike is the official RISC-V ISA Simulator and the golden reference implementation for RISC-V. It simulates the execution of RISC-V programs and is used for architecture validation and software develo
  name: RISC-V Spike ISA Simulator
  slug: spike-simulator
- description: OpenSBI is the official open-source implementation of the RISC-V Supervisor Binary Interface (SBI) specification. It provides a firmware execution environment for M-mode privileged operations and serv
  name: RISC-V OpenSBI
  slug: opensbi
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/risc-v/plans/risc-v-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/risc-v-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/risc-v/rate-limits/risc-v-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/risc-v-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/risc-v/finops/risc-v-finops.yml
  title: ''
  type: FinOps
  url: finops/risc-v-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/riscv/riscv-isa-manual/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/riscv/riscv-isa-manual/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/riscv/riscv-isa-manual/blob/main/CONTRIBUTING.md
- group: commercial
  title: CC-BY-4.0
  type: License
  url: https://github.com/riscv/riscv-isa-manual/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/risc-v/security/risc-v-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/risc-v-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riscv.org/
- group: docs
  title: ''
  type: Documentation
  url: https://riscv.org/technical/specifications/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/riscv
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/riscv-non-isa
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/riscv-software-src
- group: other
  title: ''
  type: Wiki
  url: https://wiki.riscv.org/
- group: start
  title: ''
  type: MemberPortal
  url: https://members.riscv.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riscv.org/privacy-policy/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/risc-v/refs/heads/main/json-schema/risc-v-specification-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/risc-v/refs/heads/main/json-ld/risc-v-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/risc-v/refs/heads/main/vocabulary/risc-v-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://riscv.org/feed/
- group: commercial
  href: https://artifacts.apis.io/risc-v/terms/risc-v-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/risc-v-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/risc-v/privacy/risc-v-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/risc-v-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/risc-v/data-license/risc-v-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/risc-v-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://riscv.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: RISC-V International advances the RISC-V open standard instruction set architecture (ISA), promoting open hardware development and reducing dependency on proprietary processor designs. The organization maintains the canonical RISC-V ISA specifications, profiles, non-ISA specifications, extensions, and a rich ecosystem of open-source tools including simulators, compilers, debuggers, and verification frameworks.
finops:
- has_sources: false
  method: generated
  name: RISC-V International Finops
  primary_unit: request
  service_category: API
  slug: risc-v-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/risc-v.png
json_schemas:
- name: RISC-V Specification
  property_count: 11
  slug: risc-v-specification
json_structures:
- name: RISC-V International Specification Structure
  property_count: 0
  slug: risc-v-specification-structure
jsonld:
- class_count: 32
  name: Risc V Context
  property_count: 0
  slug: risc-v-context
layout: provider
modified: '2026-05-02'
name: RISC-V International
nav: Providers
network: true
overview: 'RISC-V International is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include C API, Compilers, Hardware, Instruction Set Architecture, and Linux Foundation.


  The RISC-V International catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RISC-V International''s developer surface includes documentation, engineering blog, and 22 more developer resources.'
plans:
- name: RISC-V International Plans Pricing
  plan_count: 3
  slug: risc-v-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: RISC-V International Rate Limits
  slug: risc-v-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RISC-V International — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: risc-v-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 17.9
    discoverability: 69.6
    operational_transparency: 26.2
  previous_composite: 22.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/risc-v/risc-v-2026-06-20T193125.png
security:
- kind: domain-security
  name: RISC-V International Domain Security
  slug: risc-v-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: risc-v
tags:
- C API
- Compilers
- Hardware
- Instruction Set Architecture
- Linux Foundation
- Open Hardware
- Open Source
- Processors
- RISC-V
- Simulator
website: https://riscv.org/
---
