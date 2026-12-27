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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/promptdriven/pdd/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/promptdriven/pdd/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/promptdriven/pdd/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/promptdriven/pdd/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://promptdriven.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/promptdriven
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/promptdriven/pdd
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/promptdriven/pdd#readme
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/Yp4RTh8bG7
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptdriven.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptdriven.ai/privacy-policy
- group: build
  href: https://artifacts.apis.io/prompt-driven/packages/prompt-driven-packages.yml
  title: ''
  type: Packages
  url: packages/prompt-driven-packages.yml
- group: build
  href: https://artifacts.apis.io/prompt-driven/cli/prompt-driven-cli.yml
  title: ''
  type: CLI
  url: cli/prompt-driven-cli.yml
- group: operate
  href: https://artifacts.apis.io/prompt-driven/changelog/prompt-driven-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prompt-driven-changelog.yml
- group: agent
  href: https://artifacts.apis.io/prompt-driven/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/prompt-driven/llms/prompt-driven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prompt-driven-llms.txt
- group: agent
  href: https://artifacts.apis.io/prompt-driven/well-known/prompt-driven-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prompt-driven-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prompt-driven/security/prompt-driven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompt-driven-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prompt-driven/terms/prompt-driven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prompt-driven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prompt-driven/privacy/prompt-driven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prompt-driven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prompt-driven/eligibility/prompt-driven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prompt-driven-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/prompt-driven/data-license/prompt-driven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prompt-driven-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/promptdriven/pdd_alpha
created: '2026-07-17'
description: Prompt Driven (PDD) is the company behind Prompt-Driven Development, a prompt-native programming system in which .prompt files are the human-authored source language and traditional code (Python, TypeScript, Go, and others) is generated as an artifact. PDD ships as a single open-source Python CLI, pdd-cli, plus a local web interface, and offers agentic commands that implement GitHub issues automatically through a Define -> Generate -> Verify -> Test -> Update cycle. Positioned as "The Last Programming Language," the project is MIT-licensed, maintained by Greg Tanaka, and backed by 500 Global. It is a developer tool rather than a hosted API — there is no public REST/GraphQL API, OpenAPI spec, or MCP server; the developer surface is the CLI and its GitHub repository.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prompt-driven.png
layout: provider
modified: '2026-07-20'
name: Prompt Driven
nav: Providers
network: true
overview: 'Prompt Driven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Artificial Intelligence, Code Generation, and Developer Experience.


  Prompt Driven''s developer surface includes documentation, support, CLI, changelog, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    - against: base
      contribution: 3.0
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 21.9
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prompt-driven/prompt-driven-2026-09-02T152145.png
security:
- kind: domain-security
  name: Prompt Driven Domain Security
  slug: prompt-driven-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prompt-driven
tags:
- Company
- Developer Tools
- Artificial Intelligence
- Code Generation
- Developer Experience
- CLI
- LLM
website: https://promptdriven.ai
---
