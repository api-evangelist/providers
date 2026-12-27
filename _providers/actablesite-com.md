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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: actablesite-com Agentic Access
  operation_count: 3
  slug: actablesite-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://actablesite.com
  baseurl_source: declared
  description: The Ai Crawler Check API from actablesite-com — 1 operation(s) for ai crawler check.
  name: actablesite-com Ai Crawler Check API
  slug: actablesite-com-ai-crawler-check-api
- baseURL: https://actablesite.com
  baseurl_source: declared
  description: The Audit API from actablesite-com — 1 operation(s) for audit.
  name: actablesite-com Audit API
  slug: actablesite-com-audit-api
- baseURL: https://actablesite.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from actablesite-com — 1 operation(s) for health.
  name: actablesite-com Health API
  slug: actablesite-com-health-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/actablesite-com/mcp/actablesite-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/actablesite-com-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/actablesite-com/vocabulary/actablesite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/actablesite-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/actablesite-com/data-model/actablesite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/actablesite-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/actablesite-com/agentic-access/actablesite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/actablesite-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/actablesite-com/rules/actablesite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/actablesite-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/actablesite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/actablesite-com/errors/actablesite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/actablesite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/actablesite-com/conformance/actablesite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/actablesite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/actablesite-com/llms/actablesite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actablesite-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/actablesite-com/well-known/actablesite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actablesite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/actablesite-com/hosts/actablesite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/actablesite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/actablesite-com/vendors/actablesite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/actablesite-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/actablesite-com/security/actablesite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actablesite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actablesite.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actablesite.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actablesite.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unitedideas
- group: commercial
  href: https://artifacts.apis.io/actablesite-com/terms/actablesite-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actablesite-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actablesite-com/privacy/actablesite-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actablesite-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/actablesite-com/eligibility/actablesite-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actablesite-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/actablesite-com/data-license/actablesite-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actablesite-com-data-license.yml
created: '2026-10-29'
description: ActableSite.com provides a platform for creating and managing interactive, data‑driven web experiences. It offers tools for building dynamic sites, integrating APIs, and customizing user interfaces without extensive coding. The service targets developers, marketers, and businesses seeking rapid deployment of feature‑rich web applications, with support for analytics, SEO, and third‑party integrations. ActableSite emphasizes scalability, security, and performance, delivering a robust solution for modern digital presence.
image: https://actablesite.com/og.png
json_schemas:
- name: AuditResponse
  property_count: 0
  slug: actablesite-com-audit-response
- name: HealthResponse
  property_count: 0
  slug: actablesite-com-health-response
- name: WebsiteRequest
  property_count: 0
  slug: actablesite-com-website-request
layout: provider
modified: '2026-10-29'
name: actablesite-com
nav: Providers
network: true
overview: 'actablesite-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ai Crawler Check API, Audit API, and Health API. Tagged areas include Company, Web Platform, Low-Code, Analytics, and SEO.


  The actablesite-com catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: actablesite-com API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: actablesite-com-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.58
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 54.4
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/actablesite-com/actablesite-com-2026-11-03T120210.png
security:
- kind: domain-security
  name: actablesite-com Domain Security
  slug: actablesite-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: actablesite-com-main
  slug: actablesite-com-main
  url: https://artifacts.apis.io/actablesite-com/skills/actablesite-com-main.md
slug: actablesite-com
tags:
- Company
- Web Platform
- Low-Code
- Analytics
- SEO
website: https://actablesite.com/
---
