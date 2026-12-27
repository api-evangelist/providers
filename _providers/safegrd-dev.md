---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SafeGrd Agentic Access
  operation_count: 23
  slug: safegrd-dev-agentic-access
  summary_line: 23 operations · 2 acting
api_count: 1
apis:
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Certificates API from SafeGrd — 1 operation(s) for certificates.
  name: SafeGrd Certificates API
  slug: safegrd-dev-certificates-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Nodes API from SafeGrd — 6 operation(s) for nodes.
  name: SafeGrd Nodes API
  slug: safegrd-dev-nodes-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Orgs API from SafeGrd — 7 operation(s) for orgs.
  name: SafeGrd Orgs API
  slug: safegrd-dev-orgs-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Plans API from SafeGrd — 1 operation(s) for plans.
  name: SafeGrd Plans API
  slug: safegrd-dev-plans-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Projects API from SafeGrd — 1 operation(s) for projects.
  name: SafeGrd Projects API
  slug: safegrd-dev-projects-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Restores API from SafeGrd — 1 operation(s) for restores.
  name: SafeGrd Restores API
  slug: safegrd-dev-restores-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Snapshots API from SafeGrd — 2 operation(s) for snapshots.
  name: SafeGrd Snapshots API
  slug: safegrd-dev-snapshots-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Storage API from SafeGrd — 1 operation(s) for storage.
  name: SafeGrd Storage API
  slug: safegrd-dev-storage-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Summary API from SafeGrd — 1 operation(s) for summary.
  name: SafeGrd Summary API
  slug: safegrd-dev-summary-api
- baseURL: https://safegrd.dev
  baseurl_source: declared
  description: The Verifications API from SafeGrd — 2 operation(s) for verifications.
  name: SafeGrd Verifications API
  slug: safegrd-dev-verifications-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/safegrd-dev/capabilities/safegrd-dev-capability-edges.yml
  title: SafeGrd Business Capability Map
  type: CapabilityMap
  url: capabilities/safegrd-dev-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safegrd.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safegrd.dev/privacy
- group: agent
  href: https://artifacts.apis.io/safegrd-dev/agentic-access/safegrd-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safegrd-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/safegrd-dev/plans/safegrd-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safegrd-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/safegrd-dev/rules/safegrd-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/safegrd-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/safegrd-dev/json-ld/safegrd-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safegrd-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/safegrd-dev/vocabulary/safegrd-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safegrd-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/safegrd-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safegrd-dev/data-model/safegrd-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safegrd-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/safegrd-dev/cli/safegrd-dev-cli.yml
  title: ''
  type: CLI
  url: cli/safegrd-dev-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://safegrd.dev/trust
- group: design
  href: https://artifacts.apis.io/safegrd-dev/errors/safegrd-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safegrd-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safegrd-dev/conformance/safegrd-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safegrd-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safegrd-dev/llms/safegrd-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safegrd-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/safegrd-dev/well-known/safegrd-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safegrd-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/safegrd-dev/well-known/safegrd-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safegrd-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/safegrd-dev/hosts/safegrd-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safegrd-dev-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://safegrd.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safegrd
- group: operate
  title: ''
  type: ChangeLog
  url: https://safegrd.dev/changelog
- group: auth
  href: https://artifacts.apis.io/safegrd-dev/authentication/safegrd-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safegrd-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/safegrd-dev/security/safegrd-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safegrd-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/safegrd-dev/security/safegrd-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safegrd-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/safegrd-dev/security/safegrd-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safegrd-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safegrd.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://safegrd.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://safegrd.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://safegrd.dev/pricing
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://safegrd.dev/dpa
- group: auth
  title: ''
  type: Compliance
  url: https://safegrd.dev/compliance
created: '2026-11-23'
description: SafeGrd provides automated database, file, and mail backups with built‑in restore testing. Backups are encrypted, locked with S3 Object Lock, and periodically restored to verify integrity. The service supports PostgreSQL, MySQL, MongoDB, and other data sources, offering free trials and plans starting at $15/month. It includes a CLI, GitHub Action, Helm chart, and MCP server for integration, and publishes open API specifications and documentation.
image: https://safegrd.dev/static/og.png
json_schemas:
- name: AddGuide
  property_count: 6
  slug: safegrd-dev-add-guide
- name: Page
  property_count: 2
  slug: safegrd-dev-page
- name: Summary
  property_count: 7
  slug: safegrd-dev-summary
jsonld:
- class_count: 4
  name: Safegrd Dev Context
  property_count: 16
  slug: safegrd-dev-context
layout: provider
modified: '2026-11-23'
name: SafeGrd
nav: Providers
network: true
overview: 'SafeGrd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Certificates API, Nodes API, Orgs API, and 7 more. Tagged areas include Backup, Database, Cloud, Security, and Automation.


  The SafeGrd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SafeGrd''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, and 25 more developer resources.'
plans:
- name: SafeGrd Plans Pricing
  plan_count: 5
  slug: safegrd-dev-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: SafeGrd API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 6
  slug: safegrd-dev-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.43
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SafeGrd Authentication
  slug: safegrd-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SafeGrd Domain Security
  slug: safegrd-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SafeGrd Vulnerability Disclosure
  slug: safegrd-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SafeGrd Trust Center
  slug: safegrd-dev-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: safegrd-dev-backup-surface
  slug: safegrd-dev-backup-surface
  url: https://artifacts.apis.io/safegrd-dev/skills/safegrd-dev-backup-surface.md
slug: safegrd-dev
tags:
- Backup
- Database
- Cloud
- Security
- Automation
website: https://safegrd.dev/
---
