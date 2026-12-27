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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Supreme Mind AI, Inc. API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Supreme Mind AI, Inc. API
  slug: suprememind-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/suprememind-ai/rules/suprememind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/suprememind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/suprememind-ai/json-ld/suprememind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suprememind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/suprememind-ai/vocabulary/suprememind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suprememind-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suprememind-ai/data-model/suprememind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suprememind-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/suprememind-ai/conventions/suprememind-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/suprememind-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/suprememind-ai/conventions/suprememind-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suprememind-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://suprememind.ai/security
- group: design
  href: https://artifacts.apis.io/suprememind-ai/conformance/suprememind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suprememind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suprememind-ai/llms/suprememind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suprememind-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/suprememind-ai/well-known/suprememind-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suprememind-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/suprememind-ai/well-known/suprememind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suprememind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/suprememind-ai/hosts/suprememind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suprememind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/suprememind-ai/vendors/suprememind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suprememind-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://suprememind.ai/security
- group: docs
  title: ''
  type: Documentation
  url: https://suprememind.ai/guides
- group: auth
  href: https://artifacts.apis.io/suprememind-ai/security/suprememind-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/suprememind-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/suprememind-ai/security/suprememind-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suprememind-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/suprememind-ai/security/suprememind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suprememind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suprememind.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://suprememind.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://suprememind.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suprememind.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suprememind.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://suprememind.ai/request-access
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.suprememind.ai/mcp
  - status: 401
    url: https://app.suprememind.ai/mcp
  - status: 200
    url: https://suprememind.ai/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Supreme Mind AI provides expert witness AI agents for litigation, offering automated analysis of case facts, cross‑examination points, settlement range estimates, and report building. Their platform supports securities, antitrust, and other civil litigation, with free example briefs and scalable pricing for law firms.
image: https://suprememind.ai/og/home.png?v=9
json_schemas:
- name: GetBriefsIdResponse
  property_count: 5
  slug: suprememind-ai-get-briefs-id-response
- name: GetExpertClassesResponse
  property_count: 4
  slug: suprememind-ai-get-expert-classes-response
- name: GetJobsIdResponse
  property_count: 5
  slug: suprememind-ai-get-jobs-id-response
- name: PostReportsAnalyzeRequest
  property_count: 3
  slug: suprememind-ai-post-reports-analyze-request
- name: PostReportsAnalyzeResponse
  property_count: 7
  slug: suprememind-ai-post-reports-analyze-response
jsonld:
- class_count: 5
  name: Suprememind Ai Context
  property_count: 3
  slug: suprememind-ai-context
layout: provider
modified: '2026-11-25'
name: Supreme Mind AI, Inc.
nav: Providers
network: true
overview: 'Supreme Mind AI, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Litigation, Expert Witness, Legal AI, and AI Agents.


  The Supreme Mind AI, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supreme Mind AI, Inc.''s developer surface includes documentation, pricing, support, and 21 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Supreme Mind AI, Inc. API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: suprememind-ai-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: first-party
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supreme Mind AI, Inc. Domain Security
  slug: suprememind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supreme Mind AI, Inc. Vulnerability Disclosure
  slug: suprememind-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Supreme Mind AI, Inc. Trust Center
  slug: suprememind-ai-trust-center
  summary_line: ISO 27001
slug: suprememind-ai
tags:
- Litigation
- Expert Witness
- Legal AI
- AI Agents
website: https://suprememind.ai/
---
