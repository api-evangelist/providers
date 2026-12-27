---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only Model Context Protocol server that exposes the FillTrust security-questionnaire guidance corpus to LLM assistants over Streamable HTTP. Five documented tools: search_questions, get_question,'
  name: FillTrust MCP Server
  slug: filltrust-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/filltrust-com/plans/filltrust-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filltrust-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filltrust-com/components/filltrust-com-components.yml
  title: ''
  type: Components
  url: components/filltrust-com-components.yml
- group: design
  href: https://artifacts.apis.io/filltrust-com/conventions/filltrust-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filltrust-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.filltrust.com/trust
- group: design
  href: https://artifacts.apis.io/filltrust-com/lifecycle/filltrust-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filltrust-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filltrust-com/conformance/filltrust-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filltrust-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filltrust-com/llms/filltrust-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filltrust-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/filltrust-com/well-known/filltrust-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filltrust-com-security.txt
- group: auth
  href: https://artifacts.apis.io/filltrust-com/well-known/filltrust-com-filltrust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filltrust-com-filltrust-security.txt
- group: agent
  href: https://artifacts.apis.io/filltrust-com/well-known/filltrust-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filltrust-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/filltrust-com/hosts/filltrust-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filltrust-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/filltrust-com/integrations/filltrust-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/filltrust-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filltrust-com/vendors/filltrust-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filltrust-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.filltrust.com/
- group: auth
  href: https://artifacts.apis.io/filltrust-com/security/filltrust-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filltrust-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filltrust-com/security/filltrust-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filltrust-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filltrust-com/security/filltrust-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filltrust-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.filltrust.com/
- group: company
  title: ''
  type: Blog
  url: https://www.filltrust.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.filltrust.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.filltrust.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.filltrust.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.filltrust.com/security
- group: operate
  title: ''
  type: Support
  url: https://www.filltrust.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.filltrust.com/onboarding
- group: start
  title: ''
  type: Login
  url: https://www.filltrust.com/login
created: '2026-11-07'
description: FillTrust is an AI security questionnaire automation service that drafts answers to vendor security questionnaires (CAIQ, SIG, ISO and similar) from a company's own SOC 2 report, ISO certificate, policies, pen test summaries and answer library. Every drafted answer cites the source passage it came from, and answers the evidence does not support are left blank rather than invented. The product also offers a free hosted Trust Center, a browser extension, and a read-only MCP server that exposes the FillTrust guidance corpus to assistants over HTTP.
image: https://www.filltrust.com/favicon.ico
layout: provider
mcp_servers:
- description: ''
  name: FillTrust MCP Server
  slug: mcp
modified: '2026-11-07'
name: FillTrust
nav: Providers
network: true
overview: 'FillTrust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security Questionnaires, Vendor Risk, Compliance Automation, Trust Center, and SOC 2.


  FillTrust''s developer surface includes documentation, engineering blog, pricing, support, signup flow, and 21 more developer resources.'
plans:
- name: FillTrust Plans Pricing
  plan_count: 4
  slug: filltrust-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: FillTrust Rate Limits
  slug: filltrust-com-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 85.0
    operational_transparency: 4.8
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FillTrust Authentication
  slug: filltrust-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FillTrust Domain Security
  slug: filltrust-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FillTrust Vulnerability Disclosure
  slug: filltrust-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FillTrust Trust Center
  slug: filltrust-com-trust-center
  summary_line: SOC 2
slug: filltrust-com
tags:
- Security Questionnaires
- Vendor Risk
- Compliance Automation
- Trust Center
- SOC 2
- CAIQ
- MCP
- AI Drafting
website: https://www.filltrust.com/
---
