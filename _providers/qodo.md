---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI pair-programmer delivered as JetBrains and VS Code IDE plugins for context-aware code generation, test generation, and documentation. It is an editor extension and does not expose a public HTTP API
  name: Qodo Gen
  slug: qodo-gen
- description: Terminal runtime for building, running, and managing AI agents across the SDLC, installed via npm (@qodo/command). Agents can be exposed locally as HTTP services (--webhook), as a web UI (--ui), or as
  name: Qodo Command/CLI
  slug: qodo-command-cli
- description: Terminal agent runner; serve agents as HTTP APIs or MCP services.
  name: Qodo Command API
  slug: qodo-gen-qodo-command-api
- description: AI coding assistant IDE plugin - generation, chat, and test generation.
  name: Qodo Gen API
  slug: qodo-gen-qodo-gen-api
- description: Agentic pull request review Git app (built on open-source PR-Agent).
  name: Qodo Merge API
  slug: qodo-gen-qodo-merge-api
- description: Use the User management API to list, invite, update, and remove members in your Qodo organization.
  name: Qodo User Management API
  slug: qodo-user-management-api
- baseURL: https://qodo-platform.{tenant}.st.qodo.ai
  baseurl_source: declared
  description: Manage registered users and pending invitations. Organization owner access is required.
  name: Qodo Platform API
  slug: qodo-platform-api
artifact_total: 20
collections:
- collection_type: open
  name: Qodo
  slug: open-qodo
common:
- group: build
  href: https://artifacts.apis.io/qodo/cli/qodo-cli.yml
  title: ''
  type: CLI
  url: cli/qodo-cli.yml
- group: operate
  href: https://artifacts.apis.io/qodo/changelog/qodo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qodo-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.qodo.ai/
- group: auth
  href: https://artifacts.apis.io/qodo/security/qodo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/qodo-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/qodo/conformance/qodo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qodo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qodo/llms/qodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qodo-llms.txt
- group: other
  href: https://artifacts.apis.io/qodo/a2a/qodo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/qodo-a2a.yml
- group: auth
  href: https://artifacts.apis.io/qodo/well-known/qodo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qodo-security.txt
- group: auth
  href: https://artifacts.apis.io/qodo/well-known/qodo-qodo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qodo-qodo-security.txt
- group: agent
  href: https://artifacts.apis.io/qodo/well-known/qodo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qodo-well-known.yml
- group: other
  href: https://artifacts.apis.io/qodo/hosts/qodo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qodo-hosts.yml
- group: build
  href: https://artifacts.apis.io/qodo/integrations/qodo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/qodo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/qodo/vendors/qodo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qodo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qodo.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.qodo.ai/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qodo.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qodo.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.qodo.ai/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qodo.ai/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qodo.ai\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qodo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qodo.ai/pricing/
- group: auth
  href: https://artifacts.apis.io/qodo/security/qodo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qodo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qodo/security/qodo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qodo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qodo/security/qodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qodo-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qodo-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qodoai
- group: company
  title: ''
  type: Website
  url: https://www.qodo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qodo.ai
- group: commercial
  href: https://artifacts.apis.io/qodo/plans/qodo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qodo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qodo/rate-limits/qodo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qodo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qodo/finops/qodo-finops.yml
  title: ''
  type: FinOps
  url: finops/qodo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.qodo.ai/feed/
- group: company
  title: ''
  type: Blog
  url: https://www.qodo.ai/blog/
- group: other
  href: https://artifacts.apis.io/qodo/compliance/qodo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qodo-compliance.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Codium-ai
coverage:
  detail: Documentation is rendered via Mintlify JavaScript and provides no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.qodo.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-21'
description: Qodo (formerly CodiumAI) is an AI code-integrity platform for automated code review, test generation, and code quality across the SDLC. Its developer surface is delivered primarily as a hosted Git app and open-source PR-Agent (Qodo Merge), IDE plugins (Qodo Gen), and a terminal agent runtime (Qodo Command/CLI) rather than a broad public HTTP API.
finops:
- has_sources: true
  method: generated
  name: Qodo Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: qodo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qodo.png
json_schemas:
- name: InviteUsersRequest
  property_count: 2
  slug: codiumai-invite-users-request
- name: InviteUsersResponse
  property_count: 2
  slug: codiumai-invite-users-response
- name: MemberPage
  property_count: 5
  slug: codiumai-member-page
- name: Member
  property_count: 11
  slug: codiumai-member
- name: UpdateMemberRequest
  property_count: 3
  slug: codiumai-update-member-request
- name: UpdateMemberResponse
  property_count: 4
  slug: codiumai-update-member-response
layout: provider
modified: '2026-09-16'
name: Qodo
nav: Providers
network: true
overview: 'Qodo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Platform API, and 6 more. Tagged areas include Artificial Intelligence, Code Review, Code Integrity, Developer Tools, and Pull Requests.


  Qodo''s developer surface includes CLI, changelog, support, getting-started guide, API reference, pricing, documentation, and 29 more developer resources.'
plans:
- name: Qodo Plans Pricing
  plan_count: 3
  slug: qodo-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Qodo Rate Limits
  slug: qodo-rate-limits
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.0
    catalog_earned_first_party: 12.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 4.5
    contract_quality: 61.7
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 55.2
  provenance:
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
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qodo/qodo-2026-09-02T152526.png
security:
- kind: domain-security
  name: Qodo Domain Security
  slug: qodo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qodo Vulnerability Disclosure
  slug: qodo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Qodo Trust Center
  slug: qodo-trust-center
  summary_line: SOC 2
slug: qodo
tags:
- Artificial Intelligence
- Code Review
- Code Integrity
- Developer Tools
- Pull Requests
website: https://www.qodo.ai
---
