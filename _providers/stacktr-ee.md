---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 5
  name: Stacktree Agentic Access
  operation_count: 74
  slug: stacktr-ee-agentic-access
  summary_line: 74 operations · 51 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Tell the people who build Stacktree about a task you could not do here.
  name: Stacktree Agent feedback API
  slug: stacktr-ee-agent-feedback-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Long-lived credential management.
  name: Stacktree API keys API
  slug: stacktr-ee-api-keys-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Group published pages per client ("file this under Acme"). Publishing with a `client` field auto-creates the space; these routes exist for listing, rename, and archive.
  name: Stacktree Client spaces API
  slug: stacktr-ee-client-spaces-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Bind a user-owned hostname to a Stacktree site.
  name: Stacktree Custom domains API
  slug: stacktr-ee-custom-domains-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Viewer annotations collected from the on-page Agentation toolbar; readable and resolvable by the owner or their agent.
  name: Stacktree Feedback API
  slug: stacktr-ee-feedback-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Model Context Protocol surface — streamable-HTTP transport at /mcp, 49 tools, taking an API key or an OAuth token.
  name: Stacktree MCP API
  slug: stacktr-ee-mcp-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: OAuth 2.1 + Dynamic Client Registration (RFC 7591). See /.well-known/oauth-authorization-server.
  name: Stacktree OAuth API
  slug: stacktr-ee-oauth-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: The Provision API from Stacktree — 6 operation(s) for provision.
  name: Stacktree Provision API
  slug: stacktr-ee-provision-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Mint signed URLs that bypass per-site password gates.
  name: Stacktree Share tokens API
  slug: stacktr-ee-share-tokens-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: What the people named on an approval request approved, and the words they approved.
  name: Stacktree Sign Off API
  slug: stacktr-ee-sign-off-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: Publish, update, and delete static HTML sites.
  name: Stacktree Sites API
  slug: stacktr-ee-sites-api
- baseURL: https://api.stacktr.ee
  baseurl_source: declared
  description: 'Be called when a page is opened, commented on, approved or sent back for changes, answered through one of its forms, left unopened or about to expire, instead of polling. Signed the Standard Webhooks '
  name: Stacktree Webhooks API
  slug: stacktr-ee-webhooks-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/stacktr-ee/capabilities/stacktr-ee-capability-edges.yml
  title: Stacktree Business Capability Map
  type: CapabilityMap
  url: capabilities/stacktr-ee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stacktr-ee/agentic-access/stacktr-ee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stacktr-ee-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stacktr-ee/plans/stacktr-ee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stacktr-ee-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/rules/stacktr-ee-rules.yml
  title: ''
  type: Spectral
  url: rules/stacktr-ee-rules.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/json-ld/stacktr-ee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stacktr-ee-context.jsonld
- group: design
  href: https://artifacts.apis.io/stacktr-ee/vocabulary/stacktr-ee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stacktr-ee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stacktr-ee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/data-model/stacktr-ee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stacktr-ee-data-model.yml
- group: build
  href: https://artifacts.apis.io/stacktr-ee/cli/stacktr-ee-cli.yml
  title: ''
  type: CLI
  url: cli/stacktr-ee-cli.yml
- group: operate
  href: https://artifacts.apis.io/stacktr-ee/changelog/stacktr-ee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stacktr-ee-changelog.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/conventions/stacktr-ee-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stacktr-ee-conventions.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/conventions/stacktr-ee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stacktr-ee-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://stacktr.ee/security
- group: design
  href: https://artifacts.apis.io/stacktr-ee/errors/stacktr-ee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stacktr-ee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stacktr-ee/conformance/stacktr-ee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stacktr-ee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stacktr-ee/llms/stacktr-ee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stacktr-ee-llms.txt
- group: other
  href: https://artifacts.apis.io/stacktr-ee/a2a/stacktr-ee-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stacktr-ee-a2a.yml
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/well-known/stacktr-ee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stacktr-ee-security.txt
- group: agent
  href: https://artifacts.apis.io/stacktr-ee/well-known/stacktr-ee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stacktr-ee-well-known.yml
- group: other
  href: https://artifacts.apis.io/stacktr-ee/hosts/stacktr-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stacktr-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/stacktr-ee/vendors/stacktr-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stacktr-ee-vendors.yml
- group: build
  href: https://artifacts.apis.io/stacktr-ee/packages/stacktr-ee-packages.yml
  title: ''
  type: SDKs
  url: packages/stacktr-ee-packages.yml
- group: build
  href: https://artifacts.apis.io/stacktr-ee/packages/stacktr-ee-packages.yml
  title: ''
  type: Packages
  url: packages/stacktr-ee-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stacktr.ee/terms
- group: auth
  title: ''
  type: Security
  url: https://stacktr.ee/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stacktr.ee/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stacktr.ee/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stacktr.ee/developers
- group: company
  title: ''
  type: Blog
  url: https://stacktr.ee/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stacktr.ee/
- group: docs
  title: ''
  type: APIReference
  url: https://stacktr.ee/changelog
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/scopes/stacktr-ee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stacktr-ee-scopes.yml
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/authentication/stacktr-ee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stacktr-ee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/security/stacktr-ee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stacktr-ee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/security/stacktr-ee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stacktr-ee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stacktr-ee/security/stacktr-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacktr-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stacktr.ee/
created: '2026-11-25'
description: Stacktree provides a publish primitive for HTML emitted by AI agents. It allows agents to call publish_html, receive an unguessable URL, and replace it across iterations. Built on Cloudflare Workers, R2, and D1, it runs as a single-binary worker with no per-seat fees, no DNS setup, and offers free pages for 24‑hour trials. The platform supports custom domains, OAuth, rate limits, and integrates with Claude, Codex, and other AI tools, targeting developers building autonomous workflows.
image: https://stacktr.ee/og.png?v=3
json_schemas:
- name: ClientSpace
  property_count: 8
  slug: stacktr-ee-client-space
- name: Feedback
  property_count: 20
  slug: stacktr-ee-feedback
- name: ShareTokenCreated
  property_count: 8
  slug: stacktr-ee-share-token-created
- name: ShareToken
  property_count: 10
  slug: stacktr-ee-share-token
- name: Site
  property_count: 33
  slug: stacktr-ee-site
- name: SiteUpload
  property_count: 16
  slug: stacktr-ee-site-upload
jsonld:
- class_count: 11
  name: Stacktr Ee Context
  property_count: 95
  slug: stacktr-ee-context
layout: provider
modified: '2026-11-25'
name: Stacktree
nav: Providers
network: true
overview: 'Stacktree publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent feedback API, API keys API, Client spaces API, and 9 more. Tagged areas include Company, Artificial Intelligence, Publishing, HTML, and Automation.


  The Stacktree catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stacktree''s developer surface includes CLI, changelog, pricing, engineering blog, documentation, API reference, authentication, and 30 more developer resources.'
plans:
- name: Stacktree Plans Pricing
  plan_count: 5
  slug: stacktr-ee-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Stacktree API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 5
  slug: stacktr-ee-rules
scopes:
- name: Stacktree Scopes
  scope_count: 2
  slug: stacktr-ee-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stacktree Authentication
  slug: stacktr-ee-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Stacktree Domain Security
  slug: stacktr-ee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stacktree Vulnerability Disclosure
  slug: stacktr-ee-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Stacktree Trust Center
  slug: stacktr-ee-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: stacktr-ee-mcp-publish-and-listen
  slug: stacktr-ee-mcp-publish-and-listen
  url: https://artifacts.apis.io/stacktr-ee/skills/stacktr-ee-mcp-publish-and-listen.md
- name: stacktr-ee-provision-persistent-key
  slug: stacktr-ee-provision-persistent-key
  url: https://artifacts.apis.io/stacktr-ee/skills/stacktr-ee-provision-persistent-key.md
- name: stacktr-ee-publish-large-site
  slug: stacktr-ee-publish-large-site
  url: https://artifacts.apis.io/stacktr-ee/skills/stacktr-ee-publish-large-site.md
- name: stacktr-ee-webhook-lifecycle
  slug: stacktr-ee-webhook-lifecycle
  url: https://artifacts.apis.io/stacktr-ee/skills/stacktr-ee-webhook-lifecycle.md
slug: stacktr-ee
tags:
- Company
- Artificial Intelligence
- Publishing
- HTML
- Automation
- Cloud
website: https://stacktr.ee/
---
