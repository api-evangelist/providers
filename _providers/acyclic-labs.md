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
    cli: half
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
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Acyclic Labs services as described in their documentation.
  name: Acyclic Labs API
  slug: acyclic-labs-api-2
- baseURL: https://acyclic.dev
  baseurl_source: declared
  description: Acyclic Labs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Acyclic Labs API
  slug: acyclic-labs-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/acyclic-labs/rules/acyclic-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/acyclic-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/acyclic-labs/vocabulary/acyclic-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acyclic-labs-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/acyclic-labs/cli/acyclic-labs-cli.yml
  title: ''
  type: CLI
  url: cli/acyclic-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/acyclic-labs/conformance/acyclic-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acyclic-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acyclic-labs/llms/acyclic-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acyclic-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/acyclic-labs/hosts/acyclic-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acyclic-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/acyclic-labs/vendors/acyclic-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acyclic-labs-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://acyclic.dev/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://acyclic.dev/guides/setup
- group: auth
  href: https://artifacts.apis.io/acyclic-labs/security/acyclic-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acyclic-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acyclic.dev
- group: company
  title: ''
  type: Blog
  url: https://acyclic.dev/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://acyclic.dev/mcp
  - status: 200
    url: https://acyclic.dev
  reason: partner-login
  state: gated
created: '2026-12-06'
description: Acyclic Labs is a research lab building the data, evaluations, and infrastructure to bring agent swarms to everyone. Backed by Y Combinator, the team focuses on open‑source tools, benchmark datasets, and scalable runtimes that enable developers to harness large language model agents for a wide range of tasks. Their mission is to democratize autonomous AI, making it accessible beyond elite labs, and they provide APIs, SDKs, and cloud services to support this vision.
image: https://acyclic.dev/og.png
layout: provider
modified: '2026-12-06'
name: Acyclic Labs
nav: Providers
network: true
overview: 'Acyclic Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Open Source, and Benchmarks.


  The Acyclic Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Acyclic Labs'' developer surface includes CLI, documentation, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Acyclic Labs API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: acyclic-labs-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 17.4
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
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acyclic-labs/acyclic-labs-2026-12-08T090944.png
security:
- kind: domain-security
  name: Acyclic Labs Domain Security
  slug: acyclic-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acyclic-labs
tags:
- Company
- Artificial Intelligence
- Agents
- Open Source
- Benchmarks
website: https://acyclic.dev
---
