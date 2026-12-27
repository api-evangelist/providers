---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 7
asyncapis:
- description: ''
  name: Boat Webhooks
  slug: boat-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/boat/plans/boat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boat/rules/boat-rules.yml
  title: ''
  type: Spectral
  url: rules/boat-rules.yml
- group: design
  href: https://artifacts.apis.io/boat/json-ld/boat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boat-context.jsonld
- group: design
  href: https://artifacts.apis.io/boat/vocabulary/boat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boat/asyncapi/boat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/boat/data-model/boat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boat-data-model.yml
- group: build
  href: https://artifacts.apis.io/boat/cli/boat-cli.yml
  title: ''
  type: CLI
  url: cli/boat-cli.yml
- group: design
  href: https://artifacts.apis.io/boat/conventions/boat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boat-conventions.yml
- group: design
  href: https://artifacts.apis.io/boat/conventions/boat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boat-conventions.yml
- group: auth
  href: https://artifacts.apis.io/boat/authentication/boat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boat-authentication.yml
- group: design
  href: https://artifacts.apis.io/boat/errors/boat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boat/conformance/boat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boat/llms/boat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boat-llms.txt
- group: other
  href: https://artifacts.apis.io/boat/a2a/boat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boat-a2a.yml
- group: agent
  href: https://artifacts.apis.io/boat/well-known/boat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boat-well-known.yml
- group: other
  href: https://artifacts.apis.io/boat/hosts/boat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boat-hosts.yml
- group: other
  href: https://artifacts.apis.io/boat/vendors/boat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boat.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boat.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boat.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://boat.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ariana-dot-dev
- group: company
  title: ''
  type: Blog
  url: https://boat.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.boat.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.boat.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.boat.dev/api/v1.md
- group: auth
  href: https://artifacts.apis.io/boat/security/boat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boat.dev
coverage:
  checked: '2026-12-13'
  detail: Boat is a yacht sales marketplace with no developer API.
  evidence:
  - status: 200
    url: https://boat.com
  reason: not-a-software-company
  state: none
created: '2026-12-11'
description: Boat provides cheap, powerful sandbox environments for AI agents. It offers persistent Linux virtual machines with SSH access, Docker support, and fast forking. Users get a 7‑day free trial and then pay per second, starting at $20 per month. The platform targets developers building agentic workflows, offering parallel VM agents, cloud‑based development, and easy scaling for AI‑driven applications.
image: https://boat.dev/og-boat.png
jsonld:
- class_count: 107
  name: Boat Context
  property_count: 393
  slug: boat-context
layout: provider
modified: '2026-12-11'
name: Boat
nav: Providers
network: true
overview: 'Boat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sandbox, Cloud, and Development.


  The Boat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Boat''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Boat Plans Pricing
  plan_count: 6
  slug: boat-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Boat API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 14
  slug: boat-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 53.2
    developer_ergonomics: 52.9
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 48.1
  provenance:
    conformance: first-party
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Boat Authentication
  slug: boat-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Boat Domain Security
  slug: boat-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: boat-activate-organization
  slug: boat-activate-organization
  url: https://artifacts.apis.io/boat/skills/boat-activate-organization.md
slug: boat
tags:
- Company
- Artificial Intelligence
- Sandbox
- Cloud
- Development
website: https://boat.dev
---
