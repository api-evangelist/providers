---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing cloud macOS Pods, pricing and usage. Documentation at https://macswarm.com/docs/.
  name: Macswarm API
  slug: macswarm-api
- description: Macswarm API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Macswarm API
  slug: macswarm-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/macswarm-com/capabilities/macswarm-com-capability-edges.yml
  title: Macswarm Business Capability Map
  type: CapabilityMap
  url: capabilities/macswarm-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/macswarm-com/changelog/macswarm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/macswarm-com-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/macswarm-com/plans/macswarm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macswarm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/macswarm-com/rules/macswarm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/macswarm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/macswarm-com/json-ld/macswarm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/macswarm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/macswarm-com/vocabulary/macswarm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/macswarm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/macswarm-com/data-model/macswarm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/macswarm-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://macswarm.com/docs/security/
- group: design
  href: https://artifacts.apis.io/macswarm-com/conformance/macswarm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macswarm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/macswarm-com/llms/macswarm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macswarm-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/macswarm-com/well-known/macswarm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/macswarm-com-security.txt
- group: agent
  href: https://artifacts.apis.io/macswarm-com/well-known/macswarm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macswarm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/macswarm-com/hosts/macswarm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macswarm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/macswarm-com/vendors/macswarm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macswarm-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MacSwarm
- group: operate
  title: ''
  type: ChangeLog
  url: https://macswarm.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://macswarm.com/docs/quickstart-claude-code/
- group: auth
  href: https://artifacts.apis.io/macswarm-com/security/macswarm-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/macswarm-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/macswarm-com/security/macswarm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/macswarm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macswarm-com/security/macswarm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macswarm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macswarm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://macswarm.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://macswarm.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://macswarm.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macswarm.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macswarm.com/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://macswarm.com/enterprise/contact/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/macswarm/ios-agent-kit
created: '2026-11-29'
description: Macswarm provides cloud-hosted macOS environments (Pods) for AI coding agents such as Claude Code and Codex. Developers can run iOS builds, Xcode tasks, and simulator tests on real Macs without owning hardware. The service offers a free tier with three Pod‑hours and paid plans starting at $99 per month, featuring the latest Xcode, iOS simulators, and scalable pod management.
image: https://macswarm.com/og/default.png
json_schemas:
- name: GetReposOwnerRepoAssigneesResponse
  property_count: 8
  slug: macswarm-com-get-repos-owner-repo-assignees-response
- name: GetReposOwnerRepoIssuesCommentsResponse
  property_count: 11
  slug: macswarm-com-get-repos-owner-repo-issues-comments-response
- name: PatchReposOwnerRepoIssuesCommentsResponse
  property_count: 11
  slug: macswarm-com-patch-repos-owner-repo-issues-comments-response
- name: PostReposOwnerRepoAssigneesResponse
  property_count: 18
  slug: macswarm-com-post-repos-owner-repo-assignees-response
- name: PostReposOwnerRepoIssuesIssuenumberArtifactsRequest
  property_count: 3
  slug: macswarm-com-post-repos-owner-repo-issues-issuenumber-artifacts-request
- name: PostReposOwnerRepoIssuesIssuenumberArtifactsResponse
  property_count: 11
  slug: macswarm-com-post-repos-owner-repo-issues-issuenumber-artifacts-response
jsonld:
- class_count: 8
  name: Macswarm Com Context
  property_count: 32
  slug: macswarm-com-context
layout: provider
modified: '2026-11-29'
name: Macswarm
nav: Providers
network: true
overview: 'Macswarm is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, macOS, Artificial Intelligence, and Coding Agents.


  The Macswarm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Macswarm''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Macswarm Plans Pricing
  plan_count: 4
  slug: macswarm-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Macswarm API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: macswarm-com-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macswarm-com/macswarm-com-2026-12-08T225716.png
security:
- kind: domain-security
  name: Macswarm Domain Security
  slug: macswarm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Macswarm Vulnerability Disclosure
  slug: macswarm-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Macswarm Trust Center
  slug: macswarm-com-trust-center
  summary_line: trust center published
slug: macswarm-com
tags:
- Company
- Cloud
- macOS
- Artificial Intelligence
- Coding Agents
- Software-as-a-Service
website: https://macswarm.com/
---
