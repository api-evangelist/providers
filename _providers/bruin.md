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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    mcp_server: documented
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
  score: 8.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://getbruin.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://getbruin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bruin-data.github.io/bruin/
- group: docs
  title: ''
  type: Documentation
  url: https://bruin-data.github.io/bruin/
- group: docs
  title: ''
  type: APIReference
  url: https://bruin-data.github.io/bruin/commands/overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://bruin-data.github.io/bruin/getting-started/introduction/quickstart.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bruin-data
- group: company
  title: ''
  type: Blog
  url: https://getbruin.com/blog
- group: operate
  title: ''
  type: Support
  url: https://getbruin.com/support
- group: start
  title: ''
  type: SignUp
  url: https://cloud.getbruin.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbruin.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbruin.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://getbruin.com/vulnerability-disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://getbruin.com/security
- group: auth
  href: https://artifacts.apis.io/bruin/security/bruin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bruin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bruin/security/bruin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bruin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bruin/security/bruin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bruin-domain-security.yml
- group: build
  href: https://artifacts.apis.io/bruin/packages/bruin-packages.yml
  title: ''
  type: Packages
  url: packages/bruin-packages.yml
- group: build
  href: https://artifacts.apis.io/bruin/packages/bruin-packages.yml
  title: ''
  type: SDKs
  url: packages/bruin-packages.yml
- group: build
  href: https://artifacts.apis.io/bruin/cli/bruin-cli.yml
  title: ''
  type: CLI
  url: cli/bruin-cli.yml
- group: agent
  href: https://artifacts.apis.io/bruin/mcp/bruin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bruin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bruin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bruin/llms/bruin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bruin-llms.txt
- group: design
  href: https://artifacts.apis.io/bruin/conformance/bruin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bruin-conformance.yml
- group: design
  href: https://artifacts.apis.io/bruin/lifecycle/bruin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bruin-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bruin/changelog/bruin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bruin-changelog.yml
- group: operate
  title: Bruin CLI GitHub Releases
  type: ChangeLog
  url: https://github.com/bruin-data/bruin/releases
- group: commercial
  href: https://artifacts.apis.io/bruin/terms/bruin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bruin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bruin/privacy/bruin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bruin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bruin/compliance/bruin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bruin-compliance.yml
- group: other
  href: https://artifacts.apis.io/bruin/eligibility/bruin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bruin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bruin/data-license/bruin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bruin-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bruin-data/dac
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getbruin.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Bruin is an end-to-end, open-source AI data platform that consolidates data ingestion, SQL and Python transformation, orchestration, quality checks, column-level lineage, and natural-language analytics into a single Git-native tool - positioned as a replacement for a fragmented Fivetran + dbt + Airflow + BI stack. Its developer surface is the open-source Bruin CLI (Apache-2.0, Go), the ingestr data-copy tool (MIT), a Python SDK, a VS Code extension, a GitHub Action, and a built-in Model Context Protocol server (`bruin mcp`) plus a set of packaged agent skills. Bruin Cloud adds a hosted control plane with scheduling and dashboards. Bruin is SOC 2 Type 2 audited and GDPR-compliant, and was a Techstars portfolio company. There is no public REST API; the platform is operated through the CLI, SDK, and MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bruin.png
layout: provider
mcp_servers:
- description: Bruin ships an official MCP server built into the CLI. Running `bruin mcp` starts a local stdio Model Context Protocol server that extends AI agents to query data, compare tables, ingest data, build p
  name: Bruin MCP Server
  slug: bruin
modified: '2026-10-06'
name: Bruin
nav: Providers
network: true
overview: 'Bruin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Data Engineering, Data Pipeline, and ETL.


  Bruin''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 27 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 34.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 55.0
    operational_transparency: 28.6
  previous_composite: 36.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bruin/bruin-2026-07-25T204000.png
security:
- kind: domain-security
  name: Bruin Domain Security
  slug: bruin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bruin Vulnerability Disclosure
  slug: bruin-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Bruin Trust Center
  slug: bruin-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: pipeline-diagnose
  slug: bruin-pipeline-diagnose
  url: https://artifacts.apis.io/bruin/skills/bruin-pipeline-diagnose.md
- name: quality-check-investigate
  slug: bruin-quality-check-investigate
  url: https://artifacts.apis.io/bruin/skills/bruin-quality-check-investigate.md
- name: schema-drift-check
  slug: bruin-schema-drift-check
  url: https://artifacts.apis.io/bruin/skills/bruin-schema-drift-check.md
slug: bruin
tags:
- Company
- Data
- Data Engineering
- Data Pipeline
- ETL
- ELT
- Analytics
- Data Quality
- CLI
- MCP
- Open Source
website: https://getbruin.com/
---
