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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Stateless Streamable HTTP MCP server for MergeLock. Exposes mergelock_verify_diff, which checks a unified git diff for weakened tests, CI bypasses, assertion spoofing, permissive SQL RLS policies, lea
  name: MergeLock Workspace MCP
  slug: mergelock-workspace-mcp
- description: Zero-auth stateless Streamable HTTP MCP server exposing mergelock_verify_receipt, which verifies mergelock-receipt (v1 and v2) objects, hash chains and mergelock-override-attestation.v1 documents agai
  name: MergeLock Receipt Verifier MCP
  slug: mergelock-receipt-verifier-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/darkvectorcognition-ai/plans/darkvectorcognition-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darkvectorcognition-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/darkvectorcognition-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/darkvectorcognition-ai/changelog/darkvectorcognition-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/darkvectorcognition-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/darkvectorcognition-ai/conventions/darkvectorcognition-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/darkvectorcognition-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/darkvectorcognition-ai/authentication/darkvectorcognition-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/darkvectorcognition-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/darkvectorcognition-ai/scopes/darkvectorcognition-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/darkvectorcognition-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/darkvectorcognition-ai/conformance/darkvectorcognition-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/darkvectorcognition-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/darkvectorcognition-ai/llms/darkvectorcognition-ai-mergelock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darkvectorcognition-ai-mergelock-llms.txt
- group: agent
  href: https://artifacts.apis.io/darkvectorcognition-ai/llms/darkvectorcognition-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darkvectorcognition-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/darkvectorcognition-ai/mcp/darkvectorcognition-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/darkvectorcognition-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/darkvectorcognition-ai/well-known/darkvectorcognition-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/darkvectorcognition-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/darkvectorcognition-ai/well-known/darkvectorcognition-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/darkvectorcognition-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/darkvectorcognition-ai/hosts/darkvectorcognition-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/darkvectorcognition-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/darkvectorcognition-ai/integrations/darkvectorcognition-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/darkvectorcognition-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/darkvectorcognition-ai/vendors/darkvectorcognition-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/darkvectorcognition-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/darkvectorcognition-ai/packages/darkvectorcognition-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/darkvectorcognition-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/darkvectorcognition-ai/packages/darkvectorcognition-ai-packages.yml
  title: ''
  type: Packages
  url: packages/darkvectorcognition-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://darkvectorcognition.ai/security/
- group: auth
  href: https://artifacts.apis.io/darkvectorcognition-ai/security/darkvectorcognition-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/darkvectorcognition-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/darkvectorcognition-ai/security/darkvectorcognition-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darkvectorcognition-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://darkvectorcognition.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://darkvectorcognition.ai/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dark-vector-cognition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://darkvectorcognition.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://darkvectorcognition.ai/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://darkvectorcognition.ai/mergelock/
- group: operate
  title: ''
  type: Support
  url: https://darkvectorcognition.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://darkvectorcognition.ai/field-notes/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCmc7BEgzucP2ENpQlFJ76tw
- group: start
  title: ''
  type: SignUp
  url: https://github.com/apps/mergelock-by-dvc
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://darkvectorcognition.ai/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://darkvectorcognition.ai/privacy/
created: '2026-12-24'
description: 'Dark Vector Cognition (Dark Vector Cognition LLC) builds quantitative systems and regulated-sector software, and publishes MergeLock, a deterministic, zero-LLM integrity gate for pull requests and agent-written diffs. MergeLock runs as a GitHub App that publishes check runs flagging deleted tests, hollow assertions, CI bypasses, leaked credentials and permissive SQL RLS policies, and as two Remote MCP servers: a workspace server exposing mergelock_verify_diff (OAuth 2.1 PKCE or an mlk_ workspace key) and a zero-auth receipt verifier exposing mergelock_verify_receipt for Ed25519-signed mergelock-receipt documents. The company also publishes the open-source Witness MCP session recorder, the Helm Light desktop shell, and the separately branded filings.tools and pdfmd.dev developer APIs.'
image: https://darkvectorcognition.ai/og/darkvector.png
layout: provider
mcp_servers:
- description: Remote MCP server at mergelock.darkvectorcognition.ai over streamable HTTP requiring OAuth; 3 tools listed.
  name: Dark Vector Cognition MCP Server
  slug: dvc-mergelock
modified: '2026-12-24'
name: Dark Vector Cognition
nav: Providers
network: true
overview: 'Dark Vector Cognition is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Code Review, Developer Tools, and Version Control.


  Dark Vector Cognition''s developer surface includes changelog, authentication, documentation, pricing, support, engineering blog, YouTube channel, and 25 more developer resources.'
plans:
- name: Dark Vector Cognition Plans Pricing
  plan_count: 3
  slug: darkvectorcognition-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Dark Vector Cognition Rate Limits
  slug: darkvectorcognition-ai-rate-limits
scopes:
- name: Dark Vector Cognition Scopes
  scope_count: 2
  slug: darkvectorcognition-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    base: 35.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dark Vector Cognition Authentication
  slug: darkvectorcognition-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Dark Vector Cognition Domain Security
  slug: darkvectorcognition-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dark Vector Cognition Vulnerability Disclosure
  slug: darkvectorcognition-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: darkvectorcognition-ai
tags:
- Company
- MCP
- Code Review
- Developer Tools
- Version Control
- GitHub App
- Security
- AI Agents
- Supply Chain Security
website: https://darkvectorcognition.ai/
---
