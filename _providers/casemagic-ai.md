---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CaseMagic Agentic Access
  operation_count: 1
  slug: casemagic-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://casemagic.ai
  baseurl_source: declared
  description: The Cases API from CaseMagic — 1 operation(s) for cases.
  name: CaseMagic Cases API
  slug: casemagic-ai-cases-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/casemagic-ai/capabilities/casemagic-ai-capability-edges.yml
  title: CaseMagic Business Capability Map
  type: CapabilityMap
  url: capabilities/casemagic-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/casemagic-ai/agentic-access/casemagic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/casemagic-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/casemagic-ai/plans/casemagic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/casemagic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/casemagic-ai/rules/casemagic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/casemagic-ai-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://casemagic.ai/security
- group: design
  href: https://artifacts.apis.io/casemagic-ai/errors/casemagic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/casemagic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/casemagic-ai/conformance/casemagic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/casemagic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/casemagic-ai/llms/casemagic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casemagic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/casemagic-ai/well-known/casemagic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casemagic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/casemagic-ai/hosts/casemagic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casemagic-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casemagic.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://casemagic.ai/support
- group: auth
  title: ''
  type: Security
  url: https://casemagic.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casemagic.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://casemagic.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://casemagic.ai/sign-in
- group: auth
  href: https://artifacts.apis.io/casemagic-ai/security/casemagic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/casemagic-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/casemagic-ai/security/casemagic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casemagic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casemagic.ai/
- group: commercial
  href: https://artifacts.apis.io/casemagic-ai/terms/casemagic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casemagic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casemagic-ai/privacy/casemagic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casemagic-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casemagic-ai/eligibility/casemagic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casemagic-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/casemagic-ai/ai-preferences/casemagic-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/casemagic-ai-ai-preferences.yml
created: '2026-11-04'
description: CaseMagic provides free public access to federal court case information, allowing users to search by case number, view captions, judges, status, and latest filings without a PACER login. It offers email alerts for new filings and aims to increase transparency in the US federal court system.
image: https://casemagic.ai/opengraph-image?12a60b36cfbac523
layout: provider
modified: '2026-11-04'
name: CaseMagic
nav: Providers
network: true
overview: 'CaseMagic publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cases API. Tagged areas include Legal Tech, Court Data, Alerts, and Free.


  The CaseMagic catalog on APIs.io includes 1 Spectral governance ruleset.


  CaseMagic''s developer surface includes support, pricing, and 21 more developer resources.'
plans:
- name: CaseMagic Plans Pricing
  plan_count: 3
  slug: casemagic-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CaseMagic API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: casemagic-ai-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: CaseMagic Domain Security
  slug: casemagic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CaseMagic Trust Center
  slug: casemagic-ai-trust-center
  summary_line: trust center published
slug: casemagic-ai
tags:
- Legal Tech
- Court Data
- Alerts
- Free
website: https://casemagic.ai/
---
