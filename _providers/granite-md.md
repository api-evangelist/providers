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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 13
  name: Granite Agentic Access
  operation_count: 192
  slug: granite-md-agentic-access
  summary_line: 192 operations · 124 acting · 13 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Sign-up, login, sessions, and password reset.
  name: Granite Auth API
  slug: granite-md-auth-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: 'Plans and payments (PLAN.md 1.2, Phase 7). A person buys Pro, with its first 30 days free once per person; a workspace buys Business per seat (members above Guest, at least 2) after its 30-day trial. '
  name: Granite Billing API
  slug: granite-md-billing-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Comments on notes, kept outside the Markdown file. A thread's first comment is anchored to a quote of the text with a little context before and after; clients find the quote again after edits. Mention
  name: Granite Comments API
  slug: granite-md-comments-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Google Drive references (PLAN.md Phase 11). A person connects their Google account (only the files they pick are visible to Granite), picks files, and each becomes a reference in a vault and a Markdow
  name: Granite Drive API
  slug: granite-md-drive-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Create, rename, move, and delete folders. A folder is a path prefix, there while it holds a file; moving or deleting one changes all its files in one commit.
  name: Granite Folders API
  slug: granite-md-folders-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: 'Retrieval for AI tools (Pro and Business). Granite has no built-in assistant: tools search the knowledge base and get ranked passages with citations, then answer with their own model. Only vaults the '
  name: Granite knowledge base API
  slug: granite-md-knowledge-base-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: The signed-in user.
  name: Granite Me API
  slug: granite-md-me-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Service information.
  name: Granite Meta API
  slug: granite-md-meta-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: One note shared for editing with someone, by email.
  name: Granite Note Shares API
  slug: granite-md-note-shares-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Read and change single notes by their text, for scripts and integrations. Each change is an ordinary commit that synced devices, history, and search see.
  name: Granite Notes API
  slug: granite-md-notes-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: 'The consent page and connected apps of Granite''s OAuth 2.1 server. The protocol endpoints themselves (`/.well-known/oauth-authorization-server`, `/oauth/register`, `/oauth/authorize`, `/oauth/token`, '
  name: Granite OAuth API
  slug: granite-md-oauth-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Public pages of published notes.
  name: Granite Publish API
  slug: granite-md-publish-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Full-text search over notes.
  name: Granite Search API
  slug: granite-md-search-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Shopify stores connected with the Granite for Shopify app.
  name: Granite Shopify API
  slug: granite-md-shopify-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: The sync protocol (PLAN.md Appendix B).
  name: Granite Sync API
  slug: granite-md-sync-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: The vault's note templates (Markdown notes in its templates folder), and notes made from them.
  name: Granite Templates API
  slug: granite-md-templates-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Vaults (folders of notes that sync).
  name: Granite Vaults API
  slug: granite-md-vaults-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: Signed HTTP callbacks for vault events, and integrations built on them. Granite posts a JSON `WebhookEvent` to your URL within seconds of each change. Integrations connect a service to one vault so it
  name: Granite Webhooks API
  slug: granite-md-webhooks-api
- baseURL: https://api.granite.md
  baseurl_source: declared
  description: 'Company workspaces (Business plan): members with roles (owner, admin, member, guest), invitations by email or link, and verified email domains that let colleagues join. Anyone who is not a member gets'
  name: Granite Workspaces API
  slug: granite-md-workspaces-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/granite-md/capabilities/granite-md-capability-edges.yml
  title: Granite Business Capability Map
  type: CapabilityMap
  url: capabilities/granite-md-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/granite-md/agentic-access/granite-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/granite-md-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/granite-md/plans/granite-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/granite-md-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/granite-md/rules/granite-md-rules.yml
  title: ''
  type: Spectral
  url: rules/granite-md-rules.yml
- group: design
  href: https://artifacts.apis.io/granite-md/json-ld/granite-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/granite-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/granite-md/vocabulary/granite-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/granite-md-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/granite-md/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/granite-md/data-model/granite-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/granite-md-data-model.yml
- group: build
  href: https://artifacts.apis.io/granite-md/cli/granite-md-cli.yml
  title: ''
  type: CLI
  url: cli/granite-md-cli.yml
- group: operate
  href: https://artifacts.apis.io/granite-md/changelog/granite-md-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/granite-md-changelog.yml
- group: design
  href: https://artifacts.apis.io/granite-md/conventions/granite-md-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/granite-md-conventions.yml
- group: design
  href: https://artifacts.apis.io/granite-md/conventions/granite-md-conventions.yml
  title: ''
  type: Conventions
  url: conventions/granite-md-conventions.yml
- group: auth
  href: https://artifacts.apis.io/granite-md/authentication/granite-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/granite-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/granite-md/errors/granite-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/granite-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/granite-md/conformance/granite-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/granite-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/granite-md/llms/granite-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granite-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/granite-md/well-known/granite-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/granite-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/granite-md/hosts/granite-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/granite-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/granite-md/vendors/granite-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/granite-md-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://granite.md/terms
- group: operate
  title: ''
  type: Support
  url: https://granite.md/help
- group: auth
  title: ''
  type: Security
  url: https://granite.md/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://granite.md/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://granite.md/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://granite.md/help/getting-started
- group: auth
  href: https://artifacts.apis.io/granite-md/security/granite-md-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/granite-md-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/granite-md/security/granite-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granite-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://granite.md/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.granite.md/
- group: commercial
  title: ''
  type: Pricing
  url: https://granite.md/pricing
created: '2026-11-10'
description: Granite provides an encrypted knowledge base and second brain for teams, offering plain Markdown notes, live co‑editing, SSO, audit logs, and secure AI access via the Model Context Protocol. It supports granular permissions, compliance features, and integrates with Claude, ChatGPT, and other AI assistants, targeting both individuals and enterprises.
image: https://granite.md/og.png
json_schemas:
- name: BillingStatus
  property_count: 15
  slug: granite-md-billing-status
- name: SocialLoginRequest
  property_count: 6
  slug: granite-md-social-login-request
- name: SSOConnection
  property_count: 8
  slug: granite-md-ssoconnection
- name: WebhookCreate
  property_count: 12
  slug: granite-md-webhook-create
- name: Webhook
  property_count: 16
  slug: granite-md-webhook
- name: WebhookUpdate
  property_count: 14
  slug: granite-md-webhook-update
jsonld:
- class_count: 120
  name: Granite Md Context
  property_count: 245
  slug: granite-md-context
layout: provider
modified: '2026-11-10'
name: Granite
nav: Providers
network: true
overview: 'Granite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Auth API, Billing API, Comments API, and 16 more. Tagged areas include Knowledge Base, Artificial Intelligence, Collaboration, Security, and Encryption.


  The Granite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Granite''s developer surface includes CLI, changelog, authentication, support, getting-started guide, documentation, pricing, and 23 more developer resources.'
plans:
- name: Granite Plans Pricing
  plan_count: 3
  slug: granite-md-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Granite API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 9
  slug: granite-md-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/granite-md/granite-md-2026-12-08T213120.png
security:
- kind: authentication
  name: Granite Authentication
  slug: granite-md-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Granite Domain Security
  slug: granite-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Granite Vulnerability Disclosure
  slug: granite-md-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: granite-md-connect-shopify-store
  slug: granite-md-connect-shopify-store
  url: https://artifacts.apis.io/granite-md/skills/granite-md-connect-shopify-store.md
- name: granite-md-update-profile
  slug: granite-md-update-profile
  url: https://artifacts.apis.io/granite-md/skills/granite-md-update-profile.md
slug: granite-md
tags:
- Knowledge Base
- Artificial Intelligence
- Collaboration
- Security
- Encryption
website: https://granite.md/
---
