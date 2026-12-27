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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nittim Agentic Access
  operation_count: 4
  slug: nittim-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://nittim.com
  baseurl_source: declared
  description: The Audit API from Nittim — 1 operation(s) for audit.
  name: Nittim Audit API
  slug: nittim-com-audit-api
- baseURL: https://nittim.com
  baseurl_source: declared
  description: The Reports API from Nittim — 1 operation(s) for reports.
  name: Nittim Reports API
  slug: nittim-com-reports-api
- baseURL: https://nittim.com
  baseurl_source: declared
  description: The Source API from Nittim — 2 operation(s) for source.
  name: Nittim Source API
  slug: nittim-com-source-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/nittim-com/capabilities/nittim-com-capability-edges.yml
  title: Nittim Business Capability Map
  type: CapabilityMap
  url: capabilities/nittim-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nittim-com/agentic-access/nittim-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nittim-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nittim-com/plans/nittim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nittim-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nittim-com/rules/nittim-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nittim-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nittim-com/json-ld/nittim-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nittim-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nittim-com/vocabulary/nittim-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nittim-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nittim-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nittim-com/data-model/nittim-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nittim-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nittim-com/changelog/nittim-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nittim-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/nittim-com/errors/nittim-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nittim-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nittim-com/conformance/nittim-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nittim-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nittim-com/llms/nittim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nittim-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nittim-com/well-known/nittim-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nittim-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nittim-com/well-known/nittim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nittim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nittim-com/hosts/nittim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nittim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nittim-com/vendors/nittim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nittim-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nittim.com/trust
- group: auth
  title: ''
  type: Security
  url: https://nittim.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://nittim.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://nittim.com/docs/api
- group: auth
  href: https://artifacts.apis.io/nittim-com/authentication/nittim-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nittim-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nittim-com/security/nittim-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nittim-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nittim-com/security/nittim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nittim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nittim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nittim.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://nittim.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nittim.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nittim.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://nittim.com/contact
created: '2026-11-19'
description: Nittim provides an independent security audit service for AI‑generated code. It scans code repositories, analyzes the output of AI assistants, and returns detailed vulnerability reports without storing source code. The platform emphasizes privacy, retaining only minimal metadata such as repository URLs and findings. Nittim also offers enterprise plans, pricing tiers, and a loop feature for continuous monitoring, targeting developers and organizations that rely on AI‑assisted coding.
image: https://nittim.com/opengraph-image?1ff541359db35753
json_schemas:
- name: JobAccepted
  property_count: 4
  slug: nittim-com-job-accepted
- name: JobStatus
  property_count: 10
  slug: nittim-com-job-status
- name: ReportsList
  property_count: 1
  slug: nittim-com-reports-list
- name: ScanResult
  property_count: 4
  slug: nittim-com-scan-result
- name: SourcePostBody
  property_count: 2
  slug: nittim-com-source-post-body
jsonld:
- class_count: 8
  name: Nittim Com Context
  property_count: 24
  slug: nittim-com-context
layout: provider
modified: '2026-11-19'
name: Nittim
nav: Providers
network: true
overview: 'Nittim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Audit API, Reports API, and Source API. Tagged areas include Security and AI Assistant.


  The Nittim catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nittim''s developer surface includes changelog, API reference, authentication, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: Nittim Plans Pricing
  plan_count: 6
  slug: nittim-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nittim API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: nittim-com-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 17.9
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nittim Authentication
  slug: nittim-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nittim Domain Security
  slug: nittim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nittim Vulnerability Disclosure
  slug: nittim-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: nittim-com-audit-workflow
  slug: nittim-com-audit-workflow
  url: https://artifacts.apis.io/nittim-com/skills/nittim-com-audit-workflow.md
slug: nittim-com
tags:
- Security
- AI Assistant
website: https://nittim.com/
---
