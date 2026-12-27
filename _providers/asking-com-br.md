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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.asking.com.br
  baseurl_source: declared
  description: 'Asking API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Asking API
  slug: asking-com-br-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/asking-com-br/rules/asking-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/asking-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/asking-com-br/vocabulary/asking-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asking-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/asking-com-br/conformance/asking-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asking-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asking-com-br/llms/asking-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asking-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/asking-com-br/well-known/asking-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asking-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/asking-com-br/hosts/asking-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asking-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/asking-com-br/vendors/asking-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asking-com-br-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asking.com.br/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://app.asking.com.br/signup?locale=en-US&cta_source=pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asking.com.br/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asking.com.br/hc/asking-documentation/en/categories/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asking.com.br/
- group: auth
  href: https://artifacts.apis.io/asking-com-br/security/asking-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asking-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asking.com.br/
- group: commercial
  href: https://artifacts.apis.io/asking-com-br/terms/asking-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asking-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asking-com-br/privacy/asking-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asking-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asking-com-br/eligibility/asking-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asking-com-br-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contracts were found.
  evidence:
  - status: 200
    url: https://docs.asking.com.br/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Asking provides a unified customer support platform integrating WhatsApp, Instagram, email, and chat into a single inbox. Businesses can manage conversations across multiple channels, assign owners, and reply with context, improving response efficiency and customer satisfaction. The service offers features like multi-channel messaging, team collaboration, automated workflows, and analytics, targeting small to enterprise-level companies seeking streamlined support operations.
layout: provider
modified: '2026-11-01'
name: Asking
nav: Providers
network: true
overview: 'Asking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Service, Unified Inbox, Team Collaboration, AI Assistant, and Reporting.


  The Asking catalog on APIs.io includes 1 Spectral governance ruleset.


  Asking''s developer surface includes signup flow, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Asking API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: asking-com-br-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    base: 24.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asking-com-br/asking-com-br-2026-12-08T192954.png
security:
- kind: domain-security
  name: Asking Domain Security
  slug: asking-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asking-com-br
tags:
- Customer Service
- Unified Inbox
- Team Collaboration
- AI Assistant
- Reporting
- Integration
website: https://asking.com.br/
---
