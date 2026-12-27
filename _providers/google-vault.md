---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Google Vault Agentic Access
  operation_count: 33
  slug: google-vault-agentic-access
  summary_line: 33 operations · 21 acting
api_count: 2
apis:
- baseURL: https://vault.googleapis.com
  baseurl_source: declared
  description: The Matters API from Google Vault — 8 operation(s) for matters.
  name: Google Vault Matters API
  phrasing_intents:
  - id: vault.matters.delete
    intent: Delete a matter
    question: How do I delete a matter?
  - id: vault.matters.get
    intent: Get a matter
    question: How do I look up a matter by its ID?
  - id: vault.matters.update
    intent: Rename or re-describe a matter
    question: Can I rename a matter or change its description?
  - id: vault.matters.reopen
    intent: Reopen a closed matter
    question: Can I reopen a matter that was closed?
  - id: vault.matters.undelete
    intent: Undelete a deleted matter
    question: Can I bring back a matter I deleted?
  - id: vault.matters.addPermissions
    intent: Add a collaborator to a matter
    question: How do I add someone as a collaborator on a matter?
  - id: vault.matters.removePermissions
    intent: Remove a collaborator from a matter
    question: How do I remove someone as a matter collaborator?
  - id: vault.matters.list
    intent: List matters
    question: Which matters do I have access to?
  phrasing_ops: 29
  slug: google-vault-matters-api
- baseURL: https://vault.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Vault — 3 operation(s) for operations.
  name: Google Vault Operations API
  phrasing_intents:
  - id: vault.operations.list
    intent: List long-running operations
    question: Which long-running operations have been run in Vault?
  - id: vault.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished?
  - id: vault.operations.delete
    intent: Delete a long-running operation
    question: Can I delete an operation I no longer care about?
  - id: vault.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel a long-running operation that is still running?
  phrasing_ops: 4
  slug: google-vault-operations-api
artifact_total: 33
collections:
- collection_type: open
  name: Google Vault Exports API
  slug: open-google-vault-exports-api
- collection_type: open
  name: Google Vault Exports HeldAccounts API
  slug: open-google-vault-heldaccounts-api
- collection_type: open
  name: Google Vault Exports Holds API
  slug: open-google-vault-holds-api
- collection_type: open
  name: Google Vault Exports Matters API
  slug: open-google-vault-matters-api
- collection_type: open
  name: Google Vault Exports Operations API
  slug: open-google-vault-operations-api
- collection_type: open
  name: Google Vault Exports SavedQueries API
  slug: open-google-vault-savedqueries-api
- collection_type: open
  name: Google Vault API
  slug: open-google-vault
common:
- group: other
  href: https://artifacts.apis.io/google-vault/overlays/google-vault-exports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-vault-exports-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-vault/overlays/google-vault-heldaccounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-vault-heldaccounts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-vault/overlays/google-vault-holds-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-vault-holds-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-vault/rules/google-vault-rules.yml
  title: ''
  type: Spectral
  url: rules/google-vault-rules.yml
- group: design
  href: https://artifacts.apis.io/google-vault/json-ld/google-vault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-vault-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-vault/vocabulary/google-vault-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-vault-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-vault/hosts/google-vault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-vault-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-vault/integrations/google-vault-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-vault-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-vault/capabilities/google-vault-capability-edges.yml
  title: Google Vault Business Capability Map
  type: CapabilityMap
  url: capabilities/google-vault-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/google-vault/overlays/google-vault-savedqueries-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-vault-savedqueries-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-vault/agentic-access/google-vault-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-vault-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/security/google-vault-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-vault-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/security/google-vault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-vault-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/authentication/google-vault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-vault-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/scopes/google-vault-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-vault-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/vault/quickstart/python
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/workspace/vault/release-notes
- group: company
  title: ''
  type: Blog
  url: https://workspace.google.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/workspace/vault
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/vault/guides
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/workspace/vault/reference/rest
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/workspace/vault/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.workspace.google.com/vault
- group: start
  title: ''
  type: SignUp
  url: https://workspace.google.com/business/signup/welcome
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: other
  href: https://artifacts.apis.io/google-vault/discovery/google-vault-discovery-v1.json
  title: ''
  type: Discovery
  url: discovery/google-vault-discovery-v1.json
- group: build
  href: https://artifacts.apis.io/google-vault/packages/google-vault-packages.yml
  title: ''
  type: Packages
  url: packages/google-vault-packages.yml
- group: build
  href: https://artifacts.apis.io/google-vault/packages/google-vault-packages.yml
  title: ''
  type: SDKs
  url: packages/google-vault-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-vault/well-known/google-vault-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-vault-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/well-known/google-vault-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-vault-security.txt
- group: auth
  href: https://artifacts.apis.io/google-vault/security/google-vault-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-vault-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/security/google-vault-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-vault-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/security/google-vault-trust-center.yml
  title: ''
  type: Compliance
  url: security/google-vault-trust-center.yml
- group: design
  href: https://artifacts.apis.io/google-vault/conformance/google-vault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-vault-conformance.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/authentication/google-vault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-vault-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-vault/scopes/google-vault-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-vault-scopes.yml
- group: design
  href: https://artifacts.apis.io/google-vault/conventions/google-vault-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-vault-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-vault/errors/google-vault-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-vault-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-vault/lifecycle/google-vault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-vault-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-vault/lifecycle/google-vault-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-vault-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-vault/changelog/google-vault-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-vault-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-vault/data-model/google-vault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-vault-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-vault/rate-limits/google-vault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-vault-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-vault/plans/google-vault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-vault-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-vault/finops/google-vault-finops.yml
  title: ''
  type: FinOps
  url: finops/google-vault-finops.yml
- group: agent
  href: https://artifacts.apis.io/google-vault/llms/google-vault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-vault-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-vault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/google-vault/mcp/google-vault-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/google-vault-mcp.yml
- group: start
  href: https://artifacts.apis.io/google-vault/sandbox/google-vault-sandbox.yml
  title: ''
  type: X-SandboxAbsent
  url: sandbox/google-vault-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/google-vault/terms/google-vault-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-vault-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-vault/privacy/google-vault-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-vault-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-vault/compliance/google-vault-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-vault-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-vault/eligibility/google-vault-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-vault-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-vault/ai-preferences/google-vault-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-vault-ai-preferences.yml
created: '2025-01-01'
description: Google Vault is the information-governance, legal-hold and eDiscovery service for Google Workspace. Its REST API (vault.googleapis.com v1) lets an administrator open matters, place and lift legal holds across Gmail, Drive, Groups, Chat, Voice, Calendar and Gemini, save and count search queries, and export matching data to Google Cloud Storage. Access is OAuth 2.0 only, gated on Workspace Vault privileges, and the contract is published as a Google Discovery document rather than an OpenAPI.
finops:
- has_sources: true
  method: derived
  name: Google Vault Finops
  primary_unit: user
  service_category: ''
  slug: google-vault-finops
  template: false
image: https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png
json_schemas:
- name: CancelOperationRequest
  property_count: 0
  slug: google-vault-cancel-operation-request
- name: Empty
  property_count: 0
  slug: google-vault-empty
- name: Export
  property_count: 10
  slug: google-vault-export
- name: Hold
  property_count: 7
  slug: google-vault-hold
- name: ListOperationsResponse
  property_count: 3
  slug: google-vault-list-operations-response
- name: Matter
  property_count: 5
  slug: google-vault-matter
- name: Operation
  property_count: 5
  slug: google-vault-operation
- name: Query
  property_count: 7
  slug: google-vault-query
- name: SavedQuery
  property_count: 5
  slug: google-vault-saved-query
jsonld:
- class_count: 5
  name: Google Vault Context
  property_count: 26
  slug: google-vault-context
layout: provider
modified: '2026-09-12'
name: Google Vault
nav: Providers
network: true
overview: 'Google Vault is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Matters API and Operations API. Tagged areas include eDiscovery, Legal Hold, Information Governance, Compliance, and Archiving.


  The Google Vault catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Vault''s developer surface includes authentication, getting-started guide, developer console, changelog, engineering blog, documentation, API reference, and 54 more developer resources.'
plans:
- name: Google Vault Plans Pricing
  plan_count: 4
  slug: google-vault-plans-pricing
- name: Google Vault Price Estimates
  plan_count: 0
  slug: google-vault-price-estimates
random_paper: 38
rate_limits:
- limit_count: 10
  name: Google Vault Rate Limits
  slug: google-vault-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Vault API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-vault-rules
scopes:
- name: Google Vault Scopes
  scope_count: 2
  slug: google-vault-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 79.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.17
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 86.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-vault/google-vault-2026-06-20T182245.png
security:
- kind: authentication
  name: Google Vault Authentication
  slug: google-vault-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Vault Domain Security
  slug: google-vault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vault Vulnerability Disclosure
  slug: google-vault-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Vault Trust Center
  slug: google-vault-trust-center
  summary_line: FedRAMP, CJIS, HIPAA, US Department of Defense requirements, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, SOC 2
skill_count: 3
skills:
- name: google-vault-close-and-delete-a-matter
  slug: google-vault-close-and-delete-a-matter
  url: https://artifacts.apis.io/google-vault/skills/google-vault-close-and-delete-a-matter.md
- name: google-vault-open-matter-and-place-hold
  slug: google-vault-open-matter-and-place-hold
  url: https://artifacts.apis.io/google-vault/skills/google-vault-open-matter-and-place-hold.md
- name: google-vault-size-and-run-an-export
  slug: google-vault-size-and-run-an-export
  url: https://artifacts.apis.io/google-vault/skills/google-vault-size-and-run-an-export.md
slug: google-vault
tags:
- eDiscovery
- Legal Hold
- Information Governance
- Compliance
- Archiving
- Retention
- Google Workspace
- Audit
website: https://www.google.com/
---
