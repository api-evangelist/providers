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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.eutexa.com
  baseurl_source: declared
  description: 'Eutexa API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Eutexa API
  slug: eutexa-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/eutexa-com/plans/eutexa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eutexa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eutexa-com/rules/eutexa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eutexa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eutexa-com/json-ld/eutexa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eutexa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eutexa-com/vocabulary/eutexa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eutexa-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eutexa-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eutexa-com/data-model/eutexa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eutexa-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eutexa-com/conventions/eutexa-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eutexa-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://eutexa.com/security
- group: auth
  href: https://artifacts.apis.io/eutexa-com/authentication/eutexa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eutexa-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eutexa-com/scopes/eutexa-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eutexa-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/eutexa-com/conformance/eutexa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eutexa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eutexa-com/mcp/eutexa-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eutexa-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eutexa-com/well-known/eutexa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eutexa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eutexa-com/hosts/eutexa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eutexa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eutexa-com/vendors/eutexa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eutexa-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/eutexa-com/packages/eutexa-com-packages.yml
  title: ''
  type: SDKs
  url: packages/eutexa-com-packages.yml
- group: build
  href: https://artifacts.apis.io/eutexa-com/packages/eutexa-com-packages.yml
  title: ''
  type: Packages
  url: packages/eutexa-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eutexa.com/terms
- group: operate
  title: ''
  type: Support
  url: https://eutexa.com/help
- group: auth
  title: ''
  type: Security
  url: https://eutexa.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eutexa.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://eutexa.com/docs
- group: auth
  href: https://artifacts.apis.io/eutexa-com/security/eutexa-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eutexa-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eutexa-com/security/eutexa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eutexa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eutexa-com/security/eutexa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eutexa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eutexa.com/
- group: company
  title: ''
  type: Blog
  url: https://eutexa.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eutexa.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://eutexa.com/login
- group: commercial
  href: https://artifacts.apis.io/eutexa-com/terms/eutexa-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eutexa-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eutexa-com/privacy/eutexa-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eutexa-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eutexa-com/compliance/eutexa-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eutexa-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/eutexa-com/eligibility/eutexa-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eutexa-com-eligibility.yml
created: '2026-11-07'
description: Eutexa is an AI‑native CRM designed for agencies and B2B teams. It automatically captures emails, meetings and calls, and uses AI to draft follow‑up messages, eliminating manual data entry. The platform offers AI‑powered pipeline automation, real‑time sales visibility, and workflow automation across integrations like Gmail, Outlook, LinkedIn, Slack and more. With three pricing plans starting at $39 per seat per month, Eutexa helps sales teams focus on closing deals rather than busywork.
image: https://eutexa.com/Eutexa-logo.jpg
json_schemas:
- name: PostApiV1ContactsRequest
  property_count: 2
  slug: eutexa-com-post-api-v1-contacts-request
jsonld:
- class_count: 1
  name: Eutexa Com Context
  property_count: 2
  slug: eutexa-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.eutexa.com.
  name: Eutexa MCP Server
  slug: eutexa-com-mcp-yml
modified: '2026-11-07'
name: Eutexa
nav: Providers
network: true
overview: 'Eutexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, CRM, Software-as-a-Service, B2B, and Automation.


  The Eutexa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eutexa''s developer surface includes authentication, support, documentation, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Eutexa Plans Pricing
  plan_count: 3
  slug: eutexa-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Eutexa Rate Limits
  slug: eutexa-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Eutexa API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: eutexa-com-rules
scopes:
- name: Eutexa Scopes
  scope_count: 23
  slug: eutexa-com-scopes
  summary_line: 23 scopes
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    base: 43.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 41.2
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eutexa Authentication
  slug: eutexa-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Eutexa Domain Security
  slug: eutexa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eutexa Vulnerability Disclosure
  slug: eutexa-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Eutexa Trust Center
  slug: eutexa-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 1
skills:
- name: contact-creation
  slug: eutexa-com-contact-creation
  url: https://artifacts.apis.io/eutexa-com/skills/eutexa-com-contact-creation.md
slug: eutexa-com
tags:
- Artificial Intelligence
- CRM
- Software-as-a-Service
- B2B
- Automation
website: https://eutexa.com/
---
