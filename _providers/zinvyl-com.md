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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Zinvyl Agentic Access
  operation_count: 7
  slug: zinvyl-com-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 1
apis:
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Agent Machine Payment API from Zinvyl, for agent machine payment.
  name: Zinvyl Agent Machine Payment API
  slug: zinvyl-com-agent-machine-payment-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Agent Payment Route API from Zinvyl, for agent payment route.
  name: Zinvyl Agent Payment Route API
  slug: zinvyl-com-agent-payment-route-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Network API from Zinvyl, for network.
  name: Zinvyl Network API
  slug: zinvyl-com-network-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Order Acceptance API from Zinvyl, for order acceptance.
  name: Zinvyl Order Acceptance API
  slug: zinvyl-com-order-acceptance-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Order File API from Zinvyl, for order file.
  name: Zinvyl Order File API
  slug: zinvyl-com-order-file-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Order Files API from Zinvyl, for order files.
  name: Zinvyl Order Files API
  slug: zinvyl-com-order-files-api
- baseURL: https://zinvyl.com/marketplace
  baseurl_source: declared
  description: The Order Status API from Zinvyl, for order status.
  name: Zinvyl Order Status API
  slug: zinvyl-com-order-status-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/zinvyl-com/capabilities/zinvyl-com-capability-edges.yml
  title: Zinvyl Business Capability Map
  type: CapabilityMap
  url: capabilities/zinvyl-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zinvyl-com/agentic-access/zinvyl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zinvyl-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zinvyl-com/rules/zinvyl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zinvyl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zinvyl-com/conventions/zinvyl-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zinvyl-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zinvyl-com/conventions/zinvyl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zinvyl-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zinvyl-com/errors/zinvyl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zinvyl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zinvyl-com/conformance/zinvyl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zinvyl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zinvyl-com/llms/zinvyl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zinvyl-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zinvyl-com/a2a/zinvyl-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zinvyl-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/zinvyl-com/well-known/zinvyl-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zinvyl-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zinvyl-com/well-known/zinvyl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zinvyl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zinvyl-com/hosts/zinvyl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zinvyl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zinvyl-com/vendors/zinvyl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zinvyl-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zinvyl.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://zinvyl.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zinvyl.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://zinvyl.com/marketplace/agents
- group: docs
  title: ''
  type: APIReference
  url: https://zinvyl.com/marketplace/guides/webhook-500-error-triage
- group: auth
  href: https://artifacts.apis.io/zinvyl-com/authentication/zinvyl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zinvyl-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zinvyl-com/security/zinvyl-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zinvyl-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zinvyl-com/security/zinvyl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinvyl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zinvyl.com/
created: '2026-11-29'
description: Zinvyl is a venture building and business systems company that helps turn ideas into working solutions. They offer workflow health checks, marketplace services, and custom project support, guiding clients from early signals through implementation and operation.
image: https://zinvyl.com/assets/brand/zinvyl-social-card.webp
layout: provider
modified: '2026-11-29'
name: Zinvyl
nav: Providers
network: true
overview: 'Zinvyl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agent Machine Payment API, Agent Payment Route API, Network API, and 4 more. Tagged areas include Venture Building, Business Systems, Marketplace, Workflows, and Innovation.


  The Zinvyl catalog on APIs.io includes 1 Spectral governance ruleset.


  Zinvyl''s developer surface includes getting-started guide, API reference, authentication, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Zinvyl API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: zinvyl-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 54.5
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zinvyl Authentication
  slug: zinvyl-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zinvyl Domain Security
  slug: zinvyl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zinvyl Vulnerability Disclosure
  slug: zinvyl-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zinvyl-com
tags:
- Venture Building
- Business Systems
- Marketplace
- Workflows
- Innovation
website: https://zinvyl.com/
---
