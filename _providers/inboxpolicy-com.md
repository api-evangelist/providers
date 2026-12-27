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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: inboxpolicy-com Agentic Access
  operation_count: 3
  slug: inboxpolicy-com-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.inboxpolicy.com
  baseurl_source: declared
  description: The Verification API from inboxpolicy-com — 3 operation(s) for verification.
  name: inboxpolicy-com Verification API
  slug: inboxpolicy-com-verification-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/inboxpolicy-com/agentic-access/inboxpolicy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inboxpolicy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/inboxpolicy-com/plans/inboxpolicy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inboxpolicy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inboxpolicy-com/rules/inboxpolicy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inboxpolicy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inboxpolicy-com/vocabulary/inboxpolicy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inboxpolicy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inboxpolicy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inboxpolicy-com/errors/inboxpolicy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inboxpolicy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inboxpolicy-com/conformance/inboxpolicy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inboxpolicy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inboxpolicy-com/llms/inboxpolicy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxpolicy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/inboxpolicy-com/hosts/inboxpolicy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inboxpolicy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inboxpolicy-com/vendors/inboxpolicy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inboxpolicy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inboxpolicy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inboxpolicy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://inboxpolicy.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://inboxpolicy.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.inboxpolicy.com</code
- group: auth
  href: https://artifacts.apis.io/inboxpolicy-com/authentication/inboxpolicy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inboxpolicy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inboxpolicy-com/security/inboxpolicy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxpolicy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxpolicy.com/
- group: commercial
  href: https://artifacts.apis.io/inboxpolicy-com/terms/inboxpolicy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inboxpolicy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inboxpolicy-com/privacy/inboxpolicy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inboxpolicy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inboxpolicy-com/eligibility/inboxpolicy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inboxpolicy-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/inboxpolicy-com/data-license/inboxpolicy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inboxpolicy-com-data-license.yml
created: '2026-10-30'
description: InboxPolicy provides a Send-Decision Email Verification API that helps applications determine whether to send an email to a given address. By calling a single endpoint, developers receive a decision (send, review, or avoid), confidence score, and reasoning, enabling cost‑effective email outreach and reducing bounce rates. The service is built for AI agents and integrates via REST and MCP, offering pay‑per‑call pricing and no free tier, with support for USDC payments.
image: https://inboxpolicy.com/og.png
json_schemas:
- name: CaptureSession
  property_count: 6
  slug: inboxpolicy-com-capture-session
- name: Connector
  property_count: 9
  slug: inboxpolicy-com-connector
- name: CreateRunRequest
  property_count: 7
  slug: inboxpolicy-com-create-run-request
- name: CreateSecretRequest
  property_count: 6
  slug: inboxpolicy-com-create-secret-request
- name: File
  property_count: 8
  slug: inboxpolicy-com-file
- name: Run
  property_count: 13
  slug: inboxpolicy-com-run
jsonld:
- class_count: 40
  name: Inboxpolicy Com Context
  property_count: 72
  slug: inboxpolicy-com-context
layout: provider
modified: '2026-10-30'
name: inboxpolicy-com
nav: Providers
network: true
overview: 'inboxpolicy-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Verification API. Tagged areas include Company, Email Verification, Artificial Intelligence, Payments, and Pricing.


  The inboxpolicy-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  inboxpolicy-com''s developer surface includes pricing, documentation, authentication, and 19 more developer resources.'
plans:
- name: inboxpolicy-com Plans Pricing
  plan_count: 4
  slug: inboxpolicy-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: inboxpolicy-com Rate Limits
  slug: inboxpolicy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: inboxpolicy-com API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: inboxpolicy-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.39
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inboxpolicy-com/inboxpolicy-com-2026-11-03T133725.png
security:
- kind: authentication
  name: inboxpolicy-com Authentication
  slug: inboxpolicy-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: inboxpolicy-com Domain Security
  slug: inboxpolicy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: inboxpolicy-com-agent
  slug: inboxpolicy-com-agent
  url: https://artifacts.apis.io/inboxpolicy-com/skills/inboxpolicy-com-agent.md
- name: batch-verify
  slug: inboxpolicy-com-batch-verify
  url: https://artifacts.apis.io/inboxpolicy-com/skills/inboxpolicy-com-batch-verify.md
- name: decide
  slug: inboxpolicy-com-decide
  url: https://artifacts.apis.io/inboxpolicy-com/skills/inboxpolicy-com-decide.md
- name: verify
  slug: inboxpolicy-com-verify
  url: https://artifacts.apis.io/inboxpolicy-com/skills/inboxpolicy-com-verify.md
slug: inboxpolicy-com
tags:
- Company
- Email Verification
- Artificial Intelligence
- Payments
- Pricing
website: https://inboxpolicy.com/
---
