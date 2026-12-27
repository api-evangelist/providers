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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Dutchcode B.V. Agentic Access
  operation_count: 5
  slug: rfp-ai-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://rfp.ai/api
  baseurl_source: declared
  description: Generate source-backed draft answers from project knowledge.
  name: Dutchcode B.V. Answers API
  slug: rfp-ai-answers-api
- baseURL: https://rfp.ai/api
  baseurl_source: declared
  description: List files attached to a project.
  name: Dutchcode B.V. Files API
  slug: rfp-ai-files-api
- baseURL: https://rfp.ai/api
  baseurl_source: declared
  description: Create, list, and retrieve RFP projects.
  name: Dutchcode B.V. Projects API
  slug: rfp-ai-projects-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/rfp-ai/data-model/rfp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rfp-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rfp-ai/agentic-access/rfp-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rfp-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rfp-ai/plans/rfp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rfp-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rfp-ai/rules/rfp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rfp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rfp-ai/vocabulary/rfp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rfp-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rfp-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rfp.ai/security/
- group: auth
  href: https://artifacts.apis.io/rfp-ai/authentication/rfp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rfp-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rfp-ai/errors/rfp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rfp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rfp-ai/conformance/rfp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rfp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rfp-ai/llms/rfp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rfp-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rfp-ai/a2a/rfp-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rfp-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/rfp-ai/well-known/rfp-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rfp-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/rfp-ai/well-known/rfp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rfp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rfp-ai/hosts/rfp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rfp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rfp-ai/vendors/rfp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rfp-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rfp.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://rfp.ai/support/
- group: auth
  title: ''
  type: Security
  url: https://rfp.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rfp.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://rfp.ai/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://rfp.ai/docs/how-to-connect-claude-desktop-to-rfp-ai
- group: docs
  title: ''
  type: APIReference
  url: https://rfp.ai/docs/rfp-ai-rest-api-documentation/
- group: auth
  href: https://artifacts.apis.io/rfp-ai/security/rfp-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rfp-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rfp-ai/security/rfp-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rfp-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rfp-ai/security/rfp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rfp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rfp.ai/
created: '2026-11-23'
description: RFP.ai is AI‑powered RFP response software from Dutchcode B.V., helping proposal, presales, security and compliance teams generate draft answers grounded in approved source material, with citations, confidence scores and reviewer control, streamlining audit‑heavy workflows.
image: https://rfp.ai/og/home.png
json_schemas:
- name: AskRequest
  property_count: 0
  slug: rfp-ai-ask-request
- name: AskResponse
  property_count: 0
  slug: rfp-ai-ask-response
- name: CreateProjectRequest
  property_count: 0
  slug: rfp-ai-create-project-request
- name: File
  property_count: 0
  slug: rfp-ai-file
- name: Project
  property_count: 0
  slug: rfp-ai-project
layout: provider
modified: '2026-11-23'
name: Dutchcode B.V.
nav: Providers
network: true
overview: 'Dutchcode B.V. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Answers API, Files API, and Projects API. Tagged areas include Company, Artificial Intelligence, RFP, Automation, and Productivity.


  The Dutchcode B.V. catalog on APIs.io includes 1 Spectral governance ruleset.


  Dutchcode B.V.''s developer surface includes authentication, support, pricing, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Dutchcode B.V. Plans Pricing
  plan_count: 5
  slug: rfp-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Dutchcode B.V. API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: rfp-ai-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 59.3
    developer_ergonomics: 41.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dutchcode B.V. Authentication
  slug: rfp-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dutchcode B.V. Domain Security
  slug: rfp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dutchcode B.V. Vulnerability Disclosure
  slug: rfp-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dutchcode B.V. Trust Center
  slug: rfp-ai-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: rfp-ai
tags:
- Company
- Artificial Intelligence
- RFP
- Automation
- Productivity
website: https://rfp.ai/
---
