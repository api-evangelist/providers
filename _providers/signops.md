---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: SignOps Agentic Access
  operation_count: 72
  slug: signops-agentic-access
  summary_line: 72 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Push notifications, login approval, passkeys, authenticator codes and email OTP on one REST API.
  name: SignOps API
  slug: signops-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Approve API from SignOps — 5 operation(s) for approve.
  name: SignOps Approve API
  slug: signops-approve-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Approve SDK API from SignOps — 4 operation(s) for approve sdk.
  name: SignOps Approve SDK API
  slug: signops-approve-sdk-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Authenticator API from SignOps — 6 operation(s) for authenticator.
  name: SignOps Authenticator API
  slug: signops-authenticator-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Devices API from SignOps — 4 operation(s) for devices.
  name: SignOps Devices API
  slug: signops-devices-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Email OTP API from SignOps — 6 operation(s) for email otp.
  name: SignOps Email OTP API
  slug: signops-email-otp-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Inbox API from SignOps — 7 operation(s) for inbox.
  name: SignOps Inbox API
  slug: signops-inbox-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Live Activities API from SignOps — 5 operation(s) for live activities.
  name: SignOps Live Activities API
  slug: signops-live-activities-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Passkeys API from SignOps — 5 operation(s) for passkeys.
  name: SignOps Passkeys API
  slug: signops-passkeys-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Passkeys browser API from SignOps — 4 operation(s) for passkeys browser.
  name: SignOps Passkeys browser API
  slug: signops-passkeys-browser-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Push API from SignOps — 3 operation(s) for push.
  name: SignOps Push API
  slug: signops-push-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Status API from SignOps — 1 operation(s) for status.
  name: SignOps Status API
  slug: signops-status-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Templates API from SignOps — 2 operation(s) for templates.
  name: SignOps Templates API
  slug: signops-templates-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Topics API from SignOps — 3 operation(s) for topics.
  name: SignOps Topics API
  slug: signops-topics-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Users and DPDP API from SignOps — 3 operation(s) for users and dpdp.
  name: SignOps Users and DPDP API
  slug: signops-users-and-dpdp-api
- baseURL: https://api.signops.dev
  baseurl_source: declared
  description: The Verify API from SignOps — 5 operation(s) for verify.
  name: SignOps Verify API
  slug: signops-verify-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/signops/capabilities/signops-capability-edges.yml
  title: SignOps Business Capability Map
  type: CapabilityMap
  url: capabilities/signops-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signops/agentic-access/signops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signops-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signops/rate-limits/signops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signops/plans/signops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signops-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signops/rules/signops-rules.yml
  title: ''
  type: Spectral
  url: rules/signops-rules.yml
- group: design
  href: https://artifacts.apis.io/signops/json-ld/signops-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signops-context.jsonld
- group: design
  href: https://artifacts.apis.io/signops/vocabulary/signops-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signops-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signops/data-model/signops-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signops-data-model.yml
- group: design
  href: https://artifacts.apis.io/signops/conventions/signops-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/signops-conventions.yml
- group: design
  href: https://artifacts.apis.io/signops/conventions/signops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signops-conventions.yml
- group: design
  href: https://artifacts.apis.io/signops/errors/signops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signops/conformance/signops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signops-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signops/llms/signops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signops-llms.txt
- group: build
  href: https://artifacts.apis.io/signops/mcp/signops-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/signops-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signops/mcp/signops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signops-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signops/well-known/signops-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signops-security.txt
- group: agent
  href: https://artifacts.apis.io/signops/well-known/signops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signops-well-known.yml
- group: other
  href: https://artifacts.apis.io/signops/hosts/signops-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signops-hosts.yml
- group: other
  href: https://artifacts.apis.io/signops/vendors/signops-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signops-vendors.yml
- group: build
  href: https://artifacts.apis.io/signops/packages/signops-packages.yml
  title: ''
  type: SDKs
  url: packages/signops-packages.yml
- group: build
  href: https://artifacts.apis.io/signops/packages/signops-packages.yml
  title: ''
  type: Packages
  url: packages/signops-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.signops.dev/signup
- group: auth
  title: ''
  type: Security
  url: https://signops.dev/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://signops.dev/otp-service-provider-india/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.signops.dev</code
- group: auth
  href: https://artifacts.apis.io/signops/authentication/signops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signops-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signops/security/signops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signops-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signops/security/signops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signops.dev
- group: docs
  title: ''
  type: Documentation
  url: https://signops.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://signops.dev/pricing/
- group: company
  title: ''
  type: Blog
  url: https://signops.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signops-dev
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/signops/signops-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signops.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signops.dev/privacy/
created: '2026-11-08'
description: SignOps provides an API that delivers email OTP codes, push notifications, login approvals, passkey sign‑ins, and authenticator TOTP codes. The service is aimed at developers integrating authentication into applications and works with platforms such as Supabase, Firebase, Auth0, Cognito, React Native, Flutter, and Node.js. Pricing starts with a free tier and a paid plan at $6.99 per month.
image: https://signops.dev/og.png
jsonld:
- class_count: 12
  name: Signops Context
  property_count: 52
  slug: signops-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.signops.dev.
  name: SignOps MCP Server
  slug: signops-mcp-yml
modified: '2026-11-08'
name: SignOps
nav: Providers
network: true
overview: 'SignOps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Approve API, Approve SDK API, Authenticator API, and 13 more. Tagged areas include Authentication, OTP, Push Notifications, and Passkeys.


  The SignOps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignOps'' developer surface includes signup flow, getting-started guide, authentication, documentation, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: SignOps Plans Pricing
  plan_count: 3
  slug: signops-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: SignOps Rate Limits
  slug: signops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SignOps API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: signops-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 50.6
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: SignOps Authentication
  slug: signops-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SignOps Domain Security
  slug: signops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SignOps Vulnerability Disclosure
  slug: signops-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: signops-approve-flow
  slug: signops-approve-flow
  url: https://artifacts.apis.io/signops/skills/signops-approve-flow.md
- name: signops-manage-topic-subscription
  slug: signops-manage-topic-subscription
  url: https://artifacts.apis.io/signops/skills/signops-manage-topic-subscription.md
- name: signops-manage-user-consent
  slug: signops-manage-user-consent
  url: https://artifacts.apis.io/signops/skills/signops-manage-user-consent.md
- name: signops-read-inbox-messages
  slug: signops-read-inbox-messages
  url: https://artifacts.apis.io/signops/skills/signops-read-inbox-messages.md
slug: signops
tags:
- Authentication
- OTP
- Push Notifications
- Passkeys
website: https://signops.dev
---
