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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer documentation for RISC Zero's zkVM platform, covering getting started, APIs, and integration guides.
  name: RISC Zero Developer Docs
  slug: risc-zero-developer-docs
- baseURL: https://risczero.com
  baseurl_source: declared
  description: RISC Zero API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: RISC Zero API
  slug: risc-zero-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/risc-zero/rules/risc-zero-rules.yml
  title: ''
  type: Spectral
  url: rules/risc-zero-rules.yml
- group: design
  href: https://artifacts.apis.io/risc-zero/vocabulary/risc-zero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/risc-zero-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/risc0/risc0/security/policy
- group: design
  href: https://artifacts.apis.io/risc-zero/conformance/risc-zero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/risc-zero-conformance.yml
- group: auth
  href: https://artifacts.apis.io/risc-zero/well-known/risc-zero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/risc-zero-security.txt
- group: auth
  href: https://artifacts.apis.io/risc-zero/well-known/risc-zero-risczero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/risc-zero-risczero-security.txt
- group: agent
  href: https://artifacts.apis.io/risc-zero/well-known/risc-zero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/risc-zero-well-known.yml
- group: other
  href: https://artifacts.apis.io/risc-zero/hosts/risc-zero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/risc-zero-hosts.yml
- group: other
  href: https://artifacts.apis.io/risc-zero/vendors/risc-zero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/risc-zero-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/risc0
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.risc0.com/api/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.risc0.com/
- group: auth
  href: https://artifacts.apis.io/risc-zero/security/risc-zero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/risc-zero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/risc-zero/security/risc-zero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/risc-zero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.risc0.com/
coverage:
  checked: '2026-12-20'
  detail: Developer docs are rendered client‑side via Docusaurus, no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://dev.risczero.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: RISC Zero builds zero-knowledge virtual machine (zkVM) technology that enables developers to create verifiable computation applications. By providing a universal zkVM, RISC Zero allows cryptographic proof of program execution, enhancing trust in software supply chains, financial transactions, and privacy-sensitive workloads. The platform offers SDKs, tooling, and documentation to integrate zkVM capabilities into blockchain, cloud, and on‑premise environments, empowering a wide range of industries to prove correctness without revealing underlying data.
layout: provider
modified: '2026-12-20'
name: RISC Zero
nav: Providers
network: true
overview: 'RISC Zero is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Zero Knowledge, zkVM, Verifiable Computation, and Blockchain.


  The RISC Zero catalog on APIs.io includes 1 Spectral governance ruleset.


  RISC Zero''s developer surface includes getting-started guide, documentation, and 13 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: RISC Zero API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: risc-zero-rules
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RISC Zero Domain Security
  slug: risc-zero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RISC Zero Vulnerability Disclosure
  slug: risc-zero-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: risc-zero
tags:
- Company
- Zero Knowledge
- zkVM
- Verifiable Computation
- Blockchain
website: https://www.risc0.com/
---
