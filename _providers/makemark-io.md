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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Mark Agentic Access
  operation_count: 38
  slug: makemark-io-agentic-access
  summary_line: 38 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Billing API from Mark, for billing.
  name: Mark Billing API
  slug: makemark-io-billing-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Capture API from Mark, for capture.
  name: Mark Capture API
  slug: makemark-io-capture-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Checkout API from Mark, for checkout.
  name: Mark Checkout API
  slug: makemark-io-checkout-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Details API from Mark, for details.
  name: Mark Details API
  slug: makemark-io-details-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Events API from Mark, for events.
  name: Mark Events API
  slug: makemark-io-events-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Identities API from Mark, for identities.
  name: Mark Identities API
  slug: makemark-io-identities-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Keys API from Mark, for keys.
  name: Mark Keys API
  slug: makemark-io-keys-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Libraries API from Mark, for libraries.
  name: Mark Libraries API
  slug: makemark-io-libraries-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Offers API from Mark, for offers.
  name: Mark Offers API
  slug: makemark-io-offers-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Orgs API from Mark, for orgs.
  name: Mark Orgs API
  slug: makemark-io-orgs-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Proof API from Mark, for proof.
  name: Mark Proof API
  slug: makemark-io-proof-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Proofs API from Mark, for proofs.
  name: Mark Proofs API
  slug: makemark-io-proofs-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Releases API from Mark, for releases.
  name: Mark Releases API
  slug: makemark-io-releases-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Search API from Mark, for search.
  name: Mark Search API
  slug: makemark-io-search-api
- baseURL: https://makemark.io
  baseurl_source: declared
  description: The Verify API from Mark, for verify.
  name: Mark Verify API
  slug: makemark-io-verify-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/makemark-io/agentic-access/makemark-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makemark-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/makemark-io/rate-limits/makemark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/makemark-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/makemark-io/plans/makemark-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makemark-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/rules/makemark-io-rules.yml
  title: ''
  type: Spectral
  url: rules/makemark-io-rules.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/json-ld/makemark-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makemark-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/makemark-io/vocabulary/makemark-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makemark-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makemark-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/data-model/makemark-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makemark-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/components/makemark-io-components.yml
  title: ''
  type: Components
  url: components/makemark-io-components.yml
- group: build
  href: https://artifacts.apis.io/makemark-io/cli/makemark-io-cli.yml
  title: ''
  type: CLI
  url: cli/makemark-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/makemark-io/changelog/makemark-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/makemark-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/conventions/makemark-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makemark-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/conventions/makemark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makemark-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/makemark-io/sandbox/makemark-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/makemark-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/makemark-io/scopes/makemark-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makemark-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/makemark-io/lifecycle/makemark-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/makemark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/lifecycle/makemark-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makemark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/errors/makemark-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makemark-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makemark-io/conformance/makemark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makemark-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/makemark-io/overlays/makemark-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/makemark-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/makemark-io/llms/makemark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makemark-io-llms.txt
- group: build
  href: https://artifacts.apis.io/makemark-io/mcp/makemark-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/makemark-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/makemark-io/mcp/makemark-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makemark-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/makemark-io/well-known/makemark-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/makemark-io-security.txt
- group: agent
  href: https://artifacts.apis.io/makemark-io/well-known/makemark-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makemark-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/makemark-io/hosts/makemark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makemark-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/makemark-io/integrations/makemark-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makemark-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/makemark-io/vendors/makemark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makemark-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/makemark-io/packages/makemark-io-packages.yml
  title: ''
  type: SDKs
  url: packages/makemark-io-packages.yml
- group: build
  href: https://artifacts.apis.io/makemark-io/packages/makemark-io-packages.yml
  title: ''
  type: Packages
  url: packages/makemark-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/makemark-io/authentication/makemark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makemark-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://makemark.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makemark.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://makemark.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://makemark.io/docs#quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://makemark.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://makemark.io/pricing
- group: start
  title: ''
  type: Login
  url: https://makemark.io/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makemark.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makemark.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://makemark.io/security
- group: docs
  title: ''
  type: Guides
  url: https://makemark.io/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://makemark.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mitho-Labs
- group: other
  title: ''
  type: X
  url: https://x.com/usemark_
- group: auth
  href: https://artifacts.apis.io/makemark-io/security/makemark-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makemark-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makemark-io/security/makemark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makemark-io-domain-security.yml
created: '2026-12-24'
description: Mark, a product from Mitho Labs, creates signed, timestamped records of files, videos and statements. Files are fingerprinted locally with SHA-256 and never uploaded; each mark gets an Ed25519 signature and joins a daily RFC 6962 Merkle batch anchored to Arweave, so anyone with the share link can check the issuer, the exact version and the current status of a record, even offline. Developers can mark and verify files through a REST API, an npm package and an MCP server for AI agents such as Claude and Cursor.
image: https://makemark.io/og/home.jpg
json_schemas:
- name: CompanyPost
  property_count: 10
  slug: makemark-io-company-post
- name: Receipt
  property_count: 31
  slug: makemark-io-receipt
jsonld:
- class_count: 3
  name: Makemark Io Context
  property_count: 44
  slug: makemark-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at makemark.io requiring an API key; 23 tools listed.
  name: Mark MCP Server
  slug: mark-mcp-server
modified: '2026-12-24'
name: Mark
nav: Providers
network: true
overview: 'Mark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Billing API, Capture API, Checkout API, and 12 more. Tagged areas include Company, Content Authenticity, Timestamping, Digital Signature, and Provenance.


  The Mark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mark''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 40 more developer resources.'
plans:
- name: Mark Plans Pricing
  plan_count: 8
  slug: makemark-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Mark Rate Limits
  slug: makemark-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Mark API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: makemark-io-rules
scopes:
- name: Mark Scopes
  scope_count: 3
  slug: makemark-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 65.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.0
  coverage:
    artifact_dirs: 31
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Mark Authentication
  slug: makemark-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Mark Domain Security
  slug: makemark-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mark Vulnerability Disclosure
  slug: makemark-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: buy-marks
  slug: makemark-io-buy-marks
  url: https://artifacts.apis.io/makemark-io/skills/makemark-io-buy-marks.md
- name: manage-a-record
  slug: makemark-io-manage-a-record
  url: https://artifacts.apis.io/makemark-io/skills/makemark-io-manage-a-record.md
- name: mark-a-file
  slug: makemark-io-mark-a-file
  url: https://artifacts.apis.io/makemark-io/skills/makemark-io-mark-a-file.md
- name: publish-company-release
  slug: makemark-io-publish-company-release
  url: https://artifacts.apis.io/makemark-io/skills/makemark-io-publish-company-release.md
- name: verify-a-file
  slug: makemark-io-verify-a-file
  url: https://artifacts.apis.io/makemark-io/skills/makemark-io-verify-a-file.md
slug: makemark-io
tags:
- Company
- Content Authenticity
- Timestamping
- Digital Signature
- Provenance
- Verification
- MCP
- AI Agents
website: https://makemark.io/
---
