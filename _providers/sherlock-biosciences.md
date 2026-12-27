---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://sherlock.bio/'', ''status'': 301, ''note'': ''declared website redirects to https://orasure.com/ — a different registrable domain (sherlock.bio -> orasure.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/sherlock-biosciences/security/sherlock-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sherlock-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sherlock.bio/
- group: other
  title: ''
  type: ParentCompany
  url: https://orasure.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SherlockBiosciences
- group: build
  href: https://artifacts.apis.io/sherlock-biosciences/packages/sherlock-biosciences-packages.yml
  title: ''
  type: Packages
  url: packages/sherlock-biosciences-packages.yml
- group: agent
  href: https://artifacts.apis.io/sherlock-biosciences/llms/sherlock-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sherlock-biosciences-llms.txt
coverage:
  checked: '2026-08-27'
  detail: Sherlock Biosciences was acquired by OraSure Technologies in December 2024 and fully absorbed; its own domain sherlock.bio now returns a bare 301 to orasure.com, and every contract-discovery and .well-known path probed on sherlock.bio, orasure.com and www.orasure.com returned 404, leaving a molecular-diagnostics company that never ran a developer program with no surviving API surface of any kind.
  evidence:
  - status: 301
    url: https://sherlock.bio/
  - status: 404
    url: https://sherlock.bio/openapi.json
  - status: 404
    url: https://sherlock.bio/.well-known/agent-card.json
  - status: 404
    url: https://orasure.com/openapi.json
  - status: 404
    url: https://www.orasure.com/.well-known/api-catalog
  - status: 200
    url: https://github.com/SherlockBiosciences
  reason: defunct
  state: none
created: '2026-08-27'
description: Sherlock Biosciences is a molecular diagnostics company founded in 2019 out of the Broad Institute to commercialize SHERLOCK (Specific High-sensitivity Enzymatic Reporter unLOCKing), the CRISPR-based nucleic-acid detection method developed in the Zhang lab, alongside INSPECTR, an ambient-temperature synthetic-biology amplification platform. In May 2020 it received the first FDA Emergency Use Authorization ever granted to a CRISPR-based diagnostic, for SARS-CoV-2. The company developed disposable, instrument-free molecular self-tests, led by a combined Chlamydia trachomatis and Neisseria gonorrhoeae assay. OraSure Technologies acquired Sherlock Biosciences in December 2024 and absorbed it into its rapid-diagnostics portfolio; the sherlock.bio domain now permanently redirects to orasure.com. Sherlock Biosciences is a laboratory diagnostics developer and has never operated a public developer program, HTTP API, or machine-readable API contract.
layout: provider
modified: '2026-08-27'
name: Sherlock Biosciences
nav: Providers
network: true
overview: Sherlock Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Molecular Diagnostics, CRISPR, Biotechnology, and Life Sciences.
random_paper: 23
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sherlock-biosciences/sherlock-biosciences-2026-09-02T155136.png
security:
- kind: domain-security
  name: Sherlock Biosciences Domain Security
  slug: sherlock-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sherlock-biosciences
tags:
- Diagnostics
- Molecular Diagnostics
- CRISPR
- Biotechnology
- Life Sciences
- Healthcare
- Infectious Disease
- Point of Care Testing
- Synthetic Biology
- Bioinformatics
- Acquired
website: https://sherlock.bio/
---
