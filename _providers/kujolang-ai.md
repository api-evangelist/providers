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
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kujo provides a language and developer toolchain for building AI‑native software, with a reference API documented at the Kujo Docs reference page.
  name: Kujo API
  slug: kujo
- baseURL: https://kujolang.ai
  baseurl_source: declared
  description: 'Kujo API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kujo API
  slug: kujolang-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/kujolang-ai/rules/kujolang-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kujolang-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kujolang-ai/vocabulary/kujolang-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kujolang-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kujolang-ai/conformance/kujolang-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kujolang-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kujolang-ai/llms/kujolang-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kujolang-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kujolang-ai/hosts/kujolang-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kujolang-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kujolang-ai/vendors/kujolang-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kujolang-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/kujolang-ai/packages/kujolang-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/kujolang-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/kujolang-ai/packages/kujolang-ai-packages.yml
  title: ''
  type: Packages
  url: packages/kujolang-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kujolang.ai/ecosystem/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kujolang.ai/quickstart/
- group: auth
  href: https://artifacts.apis.io/kujolang-ai/security/kujolang-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kujolang-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kujolang.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kujolang.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kujolang.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kujolang
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-kiro
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/paperclip
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-opencode
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-openclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-hermes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-pi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-gemini-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kujolang/kujo-openai
coverage:
  checked: '2026-11-14'
  detail: The only discovered OpenAPI spec is hosted at a localhost URL and does not belong to Kujo, and no other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/kujolang/crud-api/main/docs/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kujo provides a language and developer toolchain designed for building AI‑native software. It enables developers to define checks, replay recorded model responses, and inspect workflow evidence, facilitating robust AI application development and deployment.
image: https://kujolang.ai/assets/images/social/home-e87029bdedd4.jpg
layout: provider
modified: '2026-11-14'
name: Kujo
nav: Providers
network: true
overview: 'Kujo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Language, Toolchain, Development, and Kujo.


  The Kujo catalog on APIs.io includes 1 Spectral governance ruleset.


  Kujo''s developer surface includes changelog, getting-started guide, documentation, API reference, and 23 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Kujo API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: kujolang-ai-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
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
screenshot: https://apis.io/screenshots/kujolang-ai/kujolang-ai-2026-12-08T223550.png
security:
- kind: domain-security
  name: Kujo Domain Security
  slug: kujolang-ai-domain-security
  summary_line: TLSv1.3
slug: kujolang-ai
tags:
- Artificial Intelligence
- Language
- Toolchain
- Development
- Kujo
website: https://kujolang.ai/
---
