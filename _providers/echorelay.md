---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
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
  score: 43.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.echorelay.dev
  baseurl_source: declared
  description: The Keys API from EchoRelay — 1 operation(s) for keys.
  name: EchoRelay Keys API
  phrasing_intents:
  - id: post_keys
    intent: Create an API key
    question: How do I mint a new API key for my application?
  phrasing_ops: 1
  slug: echorelay-keys-api
- baseURL: https://api.echorelay.dev
  baseurl_source: declared
  description: The Projects API from EchoRelay — 1 operation(s) for projects.
  name: EchoRelay Projects API
  phrasing_intents:
  - id: get_projects
    intent: List my projects
    question: Which projects do I have in EchoRelay?
  phrasing_ops: 1
  slug: echorelay-projects-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/echorelay/plans/echorelay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echorelay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/echorelay/rules/echorelay-rules.yml
  title: ''
  type: Spectral
  url: rules/echorelay-rules.yml
- group: design
  href: https://artifacts.apis.io/echorelay/json-ld/echorelay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/echorelay-context.jsonld
- group: design
  href: https://artifacts.apis.io/echorelay/vocabulary/echorelay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/echorelay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/echorelay/data-model/echorelay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echorelay-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://echorelay.dev/trust
- group: design
  href: https://artifacts.apis.io/echorelay/conformance/echorelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echorelay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/echorelay/llms/echorelay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echorelay-llms.txt
- group: agent
  href: https://artifacts.apis.io/echorelay/mcp/echorelay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/echorelay-mcp.yml
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-status-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-kb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-kb-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-app-security.txt
- group: auth
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echorelay-api-security.txt
- group: agent
  href: https://artifacts.apis.io/echorelay/well-known/echorelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echorelay-well-known.yml
- group: other
  href: https://artifacts.apis.io/echorelay/hosts/echorelay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echorelay-hosts.yml
- group: other
  href: https://artifacts.apis.io/echorelay/vendors/echorelay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echorelay-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.echorelay.dev/
- group: auth
  title: ''
  type: Security
  url: https://echorelay.dev/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/echorelaydev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.echorelay.dev</code
- group: auth
  href: https://artifacts.apis.io/echorelay/security/echorelay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/echorelay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/echorelay/security/echorelay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echorelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echorelay/security/echorelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echorelay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echorelay.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.echorelay.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.echorelay.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://echorelay.dev/who-its-for
- group: operate
  title: ''
  type: Support
  url: https://echorelay.dev/faq
- group: company
  title: ''
  type: Blog
  url: https://echorelay.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://echorelay.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.echorelay.dev/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echorelay.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echorelay.dev/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/echorelaydev/workspace/echorelay
- group: commercial
  href: https://artifacts.apis.io/echorelay/terms/echorelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/echorelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/echorelay/privacy/echorelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/echorelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/echorelay/compliance/echorelay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/echorelay-compliance.yml
- group: other
  href: https://artifacts.apis.io/echorelay/eligibility/echorelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/echorelay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/echorelay/data-license/echorelay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/echorelay-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://echorelay.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.echorelay.dev/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://echorelay.dev/
  reason: no-developer-program
  state: none
created: '2026-10-16'
description: EchoRelay provides a managed runtime platform for building, deploying, and operating custom API integrations without writing code. It enables teams to connect partner, vendor, and customer APIs quickly, handling retries, credential management, and mapping transformations. Users can design integrations via a visual interface, test with live traffic, and publish changes without downtime, reducing integration maintenance overhead and accelerating time‑to‑value.
finops:
- has_sources: true
  method: derived
  name: EchoRelay Finops
  primary_unit: subscription
  service_category: ''
  slug: echorelay-finops
  template: false
image: https://echorelay.dev/og-image.png?v=4
json_schemas:
- name: PostKeysRequest
  property_count: 3
  slug: echorelay-post-keys-request
jsonld:
- class_count: 1
  name: Echorelay Context
  property_count: 3
  slug: echorelay-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.echorelay.dev requiring OAuth.
  name: EchoRelay MCP Server
  slug: echorelay-mcp-yml
modified: '2026-10-16'
name: EchoRelay
nav: Providers
network: true
overview: 'EchoRelay is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Keys API and Projects API. Tagged areas include Integration, Platform, Automation, No-Code, and Company.


  The EchoRelay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EchoRelay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: EchoRelay Plans Pricing
  plan_count: 3
  slug: echorelay-plans-pricing
- name: EchoRelay Price Estimates
  plan_count: 0
  slug: echorelay-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: EchoRelay API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: echorelay-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 22.0
    contract_quality: 22.1
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 33.3
  previous_composite: 52.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/echorelay/echorelay-2026-11-03T131257.png
security:
- kind: domain-security
  name: EchoRelay Domain Security
  slug: echorelay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EchoRelay Vulnerability Disclosure
  slug: echorelay-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EchoRelay Trust Center
  slug: echorelay-trust-center
  summary_line: SOC 2, PCI DSS, GDPR, CSA STAR
slug: echorelay
tags:
- Integration
- Platform
- Automation
- No-Code
- Company
website: https://echorelay.dev/
---
