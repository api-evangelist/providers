---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: adbtd Agentic Access
  operation_count: 17
  slug: adbtd-com-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: The workspace and key behind the token.
  name: adbtd Account API
  slug: adbtd-com-account-api
- description: The Check API from adbtd, for check.
  name: adbtd Check API
  slug: adbtd-com-check-api
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: Spam scoring before you send.
  name: adbtd Deliverability API
  slug: adbtd-com-deliverability-api
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: The Domains API from adbtd, for domains.
  name: adbtd Domains API
  slug: adbtd-com-domains-api
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: The Ips API from adbtd, for ips.
  name: adbtd Ips API
  slug: adbtd-com-ips-api
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: The Mailboxes API from adbtd, for mailboxes.
  name: adbtd Mailboxes API
  slug: adbtd-com-mailboxes-api
- description: The Me API from adbtd, for me.
  name: adbtd Me API
  slug: adbtd-com-me-api
- baseURL: https://adbtd.com/api/v1
  baseurl_source: declared
  description: Read and send mail through a mailbox.
  name: adbtd Messages API
  slug: adbtd-com-messages-api
artifact_total: 37
common:
- group: company
  title: ''
  type: Blog
  url: https://adbtd.com/blog/mail-tester-alternative
- group: agent
  href: https://artifacts.apis.io/adbtd-com/agentic-access/adbtd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adbtd-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/adbtd-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/conventions/adbtd-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adbtd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/conventions/adbtd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adbtd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/errors/adbtd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adbtd-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/adbtd-com/mcp/adbtd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adbtd-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/adbtd-com/integrations/adbtd-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/adbtd-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/adbtd-com/scopes/adbtd-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adbtd-com-scopes.yml
- group: other
  href: https://artifacts.apis.io/adbtd-com/capabilities/adbtd-com-capability-edges.yml
  title: adbtd Business Capability Map
  type: X-CapabilityMap
  url: capabilities/adbtd-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/adbtd-com/plans/adbtd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adbtd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/rules/adbtd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/adbtd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/json-ld/adbtd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adbtd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/adbtd-com/vocabulary/adbtd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adbtd-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/data-model/adbtd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adbtd-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/adbtd-com/security/adbtd-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adbtd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adbtd-com/authentication/adbtd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adbtd-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/adbtd-com/conformance/adbtd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adbtd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adbtd-com/llms/adbtd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adbtd-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/adbtd-com/well-known/adbtd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adbtd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/adbtd-com/well-known/adbtd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adbtd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adbtd-com/hosts/adbtd-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adbtd-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://adbtd.com/dashboard/webhooks
- group: start
  title: ''
  type: Login
  url: https://adbtd.com/login
- group: auth
  href: https://artifacts.apis.io/adbtd-com/security/adbtd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adbtd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adbtd-com/security/adbtd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adbtd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adbtd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adbtd.com/en/docs
- group: docs
  title: ''
  type: Documentation
  url: https://adbtd.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://adbtd.com/en/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://adbtd.com/signup
- group: operate
  title: ''
  type: Support
  url: https://adbtd.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://adbtd.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adbtd.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adbtd.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/adbtd-com/terms/adbtd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adbtd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adbtd-com/privacy/adbtd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adbtd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adbtd-com/eligibility/adbtd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adbtd-com-eligibility.yml
created: '2026-10-31'
description: adbtd offers a white‑label email infrastructure platform that provides dedicated SMTP and IMAP services, dedicated IP addresses, and comprehensive deliverability tools. Targeted at resellers and businesses, it includes a web dashboard, API, and webhook support. The service features domain‑level DKIM signing, bounce handling, real‑time analytics, and flexible pricing starting at $1.99 per mailbox per month and $19 per dedicated IP per month, with a minimum combined spend of $20.99.
image: https://adbtd.com/en/opengraph-image?e19519f2691cbcc7
json_schemas:
- name: CheckEmailRequest
  property_count: 7
  slug: adbtd-com-check-email-request
- name: CheckResult
  property_count: 6
  slug: adbtd-com-check-result
- name: IpOrder
  property_count: 3
  slug: adbtd-com-ip-order
- name: IpSummary
  property_count: 3
  slug: adbtd-com-ip-summary
- name: Me
  property_count: 2
  slug: adbtd-com-me
- name: MessageList
  property_count: 4
  slug: adbtd-com-message-list
- name: Message
  property_count: 14
  slug: adbtd-com-message
- name: PatchV1IpsIdRequest
  property_count: 1
  slug: adbtd-com-patch-v1-ips-id-request
- name: PostApiV1MeResponse
  property_count: 1
  slug: adbtd-com-post-api-v1-me-response
- name: PostV1CheckRequest
  property_count: 6
  slug: adbtd-com-post-v1-check-request
- name: PostV1CheckResponse
  property_count: 6
  slug: adbtd-com-post-v1-check-response
- name: PostV1DomainsRequest
  property_count: 4
  slug: adbtd-com-post-v1-domains-request
- name: PostV1IpsRequest
  property_count: 1
  slug: adbtd-com-post-v1-ips-request
- name: PostV1MailboxesIdSendRequest
  property_count: 8
  slug: adbtd-com-post-v1-mailboxes-id-send-request
- name: PostV1MailboxesRequest
  property_count: 1
  slug: adbtd-com-post-v1-mailboxes-request
- name: ReleasedIp
  property_count: 2
  slug: adbtd-com-released-ip
- name: SendMessageRequest
  property_count: 8
  slug: adbtd-com-send-message-request
- name: SendResult
  property_count: 4
  slug: adbtd-com-send-result
- name: UpdateIpRequest
  property_count: 1
  slug: adbtd-com-update-ip-request
jsonld:
- class_count: 18
  name: Adbtd Com Context
  property_count: 26
  slug: adbtd-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.adbtd.com.
  name: adbtd MCP Server
  slug: adbtd-com-mcp-yml
modified: '2026-10-31'
name: adbtd
nav: Providers
network: true
overview: 'adbtd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Check API, Deliverability API, and 5 more. Tagged areas include Email Infrastructure, SMTP, IMAP, Dedicated IP, and Deliverability.


  The adbtd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  adbtd''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 31 more developer resources.'
plans:
- name: adbtd Plans Pricing
  plan_count: 2
  slug: adbtd-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: adbtd API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: adbtd-com-rules
scopes:
- name: adbtd Scopes
  scope_count: 1
  slug: adbtd-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.94
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.2
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 41.6
    developer_ergonomics: 62.1
    discoverability: 83.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 66.7
      derived: 6
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adbtd-com/adbtd-com-2026-12-08T091020.png
security:
- kind: authentication
  name: adbtd Authentication
  slug: adbtd-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: adbtd Domain Security
  slug: adbtd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: adbtd Vulnerability Disclosure
  slug: adbtd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: adbtd-com-manage-domains
  slug: adbtd-com-manage-domains
  url: https://artifacts.apis.io/adbtd-com/skills/adbtd-com-manage-domains.md
slug: adbtd-com
tags:
- Email Infrastructure
- SMTP
- IMAP
- Dedicated IP
- Deliverability
- Webhook
- MCP
website: https://adbtd.com/
---
