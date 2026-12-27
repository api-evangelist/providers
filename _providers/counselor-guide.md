---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Counselor Guide Agentic Access
  operation_count: 8
  slug: counselor-guide-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://bicycle.guide
  baseurl_source: declared
  description: Read-only REST API over the Bicycle Guide published-guide registry that Counselor Guide is part of, covering guides, guide search, cross-book disagreements, taxonomy, the capability spine (books x gui
  name: Bicycle Guide Registry API
  slug: guide-registry-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/counselor-guide/agentic-access/counselor-guide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/counselor-guide-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/rules/counselor-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/counselor-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/vocabulary/counselor-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/counselor-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/counselor-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/conventions/counselor-guide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/counselor-guide-conventions.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/lifecycle/counselor-guide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/counselor-guide-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/errors/counselor-guide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/counselor-guide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/counselor-guide/conformance/counselor-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/counselor-guide-conformance.yml
- group: other
  href: https://artifacts.apis.io/counselor-guide/overlays/counselor-guide-guide-registry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/counselor-guide-guide-registry-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/counselor-guide/llms/counselor-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/counselor-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/counselor-guide/mcp/counselor-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/counselor-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/counselor-guide/mcp/counselor-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/counselor-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/counselor-guide/hosts/counselor-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/counselor-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/counselor-guide/vendors/counselor-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/counselor-guide-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://counselor.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://counselor.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/counselor-guide/authentication/counselor-guide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/counselor-guide-authentication.yml
- group: auth
  href: https://artifacts.apis.io/counselor-guide/security/counselor-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/counselor-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://counselor.guide/
- group: operate
  title: ''
  type: Support
  url: https://counselor.guide/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://counselor.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://counselor.guide/privacy
- group: commercial
  href: https://artifacts.apis.io/counselor-guide/terms/counselor-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/counselor-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/counselor-guide/privacy/counselor-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/counselor-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/counselor-guide/eligibility/counselor-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/counselor-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/counselor-guide/data-license/counselor-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/counselor-guide-data-license.yml
created: '2026-11-04'
description: 'Counselor Guide (counselor.guide) is a Bicycle LLC brand in the Bicycle Guide family: an evidence-based reading guide for counselors and psychotherapists that maps the core literature on clinical depth, ethical judgment and sustainable practice. It offers topic and book guides (e.g. therapeutic alliance, therapist empathy, character strengths and wellbeing), capabilities, named source disagreements, a books catalog and a personal library. The record was surfaced via the MCP registry harvest; no public API documentation was found on the site.'
image: https://counselor.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: 'Official remote MCP server advertised in counselor.guide/llms.txt and /.well-known/mcp.json: read-only access to the Bicycle Guide registry, taxonomy, capability spine and Answers. serverInfo bicycle-'
  name: Counselor Guide MCP Server (bicycle-guide-registry)
  slug: counselor-guide-mcp-server-bicycle-guide-registry
modified: '2026-11-04'
name: Counselor Guide
nav: Providers
network: true
overview: 'Counselor Guide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Bicycle Guide Registry API. Tagged areas include Company, Counseling, Psychotherapy, Mental Health, and Education.


  The Counselor Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Counselor Guide''s developer surface includes documentation, API reference, authentication, support, and 22 more developer resources.'
plans:
- name: Counselor Guide Plans Pricing
  plan_count: 0
  slug: counselor-guide-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Counselor Guide Rate Limits
  slug: counselor-guide-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Counselor Guide API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: counselor-guide-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Counselor Guide Authentication
  slug: counselor-guide-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Counselor Guide Domain Security
  slug: counselor-guide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: explore-capabilities
  slug: counselor-guide-explore-capabilities
  url: https://artifacts.apis.io/counselor-guide/skills/counselor-guide-explore-capabilities.md
- name: find-a-guide
  slug: counselor-guide-find-a-guide
  url: https://artifacts.apis.io/counselor-guide/skills/counselor-guide-find-a-guide.md
slug: counselor-guide
tags:
- Company
- Counseling
- Psychotherapy
- Mental Health
- Education
- Professional Development
- Books
- MCP
website: https://counselor.guide/
---
