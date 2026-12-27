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
    agent_skills: documented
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at https://docs.peck.to/, but no machine‑readable contract was found.
  name: Peck.to API
  slug: peckto-api
- description: 'Peck.to API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Peck.to API
  slug: peck-to-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/peck-to/rules/peck-to-rules.yml
  title: ''
  type: Spectral
  url: rules/peck-to-rules.yml
- group: design
  href: https://artifacts.apis.io/peck-to/vocabulary/peck-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peck-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peck-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/peck-to/cli/peck-to-cli.yml
  title: ''
  type: CLI
  url: cli/peck-to-cli.yml
- group: design
  href: https://artifacts.apis.io/peck-to/conformance/peck-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peck-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peck-to/llms/peck-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peck-to-llms.txt
- group: other
  href: https://artifacts.apis.io/peck-to/hosts/peck-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peck-to-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.peck.to/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@bsv/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.peck.to/start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.peck.to/
- group: auth
  href: https://artifacts.apis.io/peck-to/security/peck-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peck-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peck.to/
coverage:
  detail: Docs are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other contract was discovered after exhaustive probing.
  evidence:
  - status: 0
    url: https://api.peck.to/openapi.json
  - status: 0
    url: https://api.peck.to/openapi.yaml
  - status: 0
    url: https://api.peck.to/swagger.json
  - status: 404
    url: https://mcp.peck.to/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Peck.to is a sovereign social network powered by Bitcoin, enabling users to post content that is cryptographically signed with their own local wallet and permanently recorded on the blockchain. This architecture ensures censorship resistance, true ownership, and immutable provenance of posts. The platform also offers a suite of related apps such as peck.world, peck.press, peck.bio, peck.ink, and peck.cat, all leveraging the Bitcoin Schema for interoperable data indexing and sharing across services.
image: https://peck.to/og.png
layout: provider
modified: '2026-11-20'
name: Peck.to
nav: Providers
network: true
overview: 'Peck.to is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social, Bitcoin, Decentralized, Sovereign, and Networks.


  The Peck.to catalog on APIs.io includes 1 Spectral governance ruleset.


  Peck.to''s developer surface includes CLI, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Peck.to API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: peck-to-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peck.to Domain Security
  slug: peck-to-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peck-to
tags:
- Social
- Bitcoin
- Decentralized
- Sovereign
- Networks
website: https://peck.to/
---
