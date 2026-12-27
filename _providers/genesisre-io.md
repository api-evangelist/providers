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
    agent_card: near-conformant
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
  score: 5.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GENESIS Agentic Access
  operation_count: 2
  slug: genesisre-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public capability discovery for non-confidential ProofRelay evaluation.
  name: ProofRelay Public Evaluation API
  slug: proofrelay-public-evaluation-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/genesisre-io/agentic-access/genesisre-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genesisre-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/genesisre-io/rules/genesisre-io-rules.yml
  title: ''
  type: Spectral
  url: rules/genesisre-io-rules.yml
- group: design
  href: https://artifacts.apis.io/genesisre-io/json-ld/genesisre-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genesisre-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/genesisre-io/vocabulary/genesisre-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genesisre-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genesisre-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genesisre-io/data-model/genesisre-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genesisre-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/genesisre-io/conformance/genesisre-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genesisre-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genesisre-io/llms/genesisre-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genesisre-io-llms.txt
- group: other
  href: https://artifacts.apis.io/genesisre-io/a2a/genesisre-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genesisre-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/genesisre-io/hosts/genesisre-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesisre-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/genesisre-io/vendors/genesisre-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesisre-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://genesisre.io/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genesisre.io/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GENESISRE
- group: auth
  href: https://artifacts.apis.io/genesisre-io/security/genesisre-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesisre-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genesisre.io/
- group: docs
  title: ''
  type: Documentation
  url: https://genesisre.io/developers/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genesisre.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://genesisre.io/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://genesisre.io/blog
created: '2026-11-09'
description: GENESIS provides evidence-led operations software that helps teams identify missing evidence, route resolutions, and ensure decisions are well-documented. The platform offers workflows such as freight invoice review, a ProofRelay verification layer, and tools for building custom evidence gaps solutions. It aims to improve operational efficiency and accountability across real estate, brokerage, lending, and compliance domains.
image: https://genesisre.io/brand/genesis-primary-mark-1024.png
jsonld:
- class_count: 3
  name: Genesisre Io Context
  property_count: 15
  slug: genesisre-io-context
layout: provider
modified: '2026-11-09'
name: GENESIS
nav: Providers
network: true
overview: 'GENESIS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Genesis, Evidence, Workflows, Real Estate, and Compliance.


  The GENESIS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GENESIS''s developer surface includes documentation, getting-started guide, engineering blog, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: GENESIS API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: genesisre-io-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesisre-io/genesisre-io-2026-12-08T211639.png
security:
- kind: domain-security
  name: GENESIS Domain Security
  slug: genesisre-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-proofrelay-public-capabilities
  slug: genesisre-io-get-proofrelay-public-capabilities
  url: https://artifacts.apis.io/genesisre-io/skills/genesisre-io-get-proofrelay-public-capabilities.md
slug: genesisre-io
tags:
- Genesis
- Evidence
- Workflows
- Real Estate
- Compliance
website: https://genesisre.io/
---
