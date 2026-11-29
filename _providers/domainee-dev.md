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
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: domainee-dev Agentic Access
  operation_count: 51
  slug: domainee-dev-agentic-access
  summary_line: 51 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Verify that DNS records resolve to the expected values.
  name: domainee-dev DNS API
  slug: domainee-dev-dns-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Search, register, renew, and manage domains bought through Domainee.
  name: domainee-dev Domain purchases API
  slug: domainee-dev-domain-purchases-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Connect and verify your customers' custom domains.
  name: domainee-dev Domains API
  slug: domainee-dev-domains-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  conformant_ops: 17
  description: Keyless diagnostic lookups. No Authorization header required.
  name: domainee-dev Free tools API
  slug: domainee-dev-free-tools-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Prove to your origin that a request came through Domainee.
  name: domainee-dev Origin secret API
  slug: domainee-dev-origin-secret-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Generic workspace-scoped objects.
  name: domainee-dev Projects API
  slug: domainee-dev-projects-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Health and discovery endpoints.
  name: domainee-dev Service API
  slug: domainee-dev-service-api
- baseURL: https://api.domainee.dev
  baseurl_source: declared
  description: Subscribe to domain lifecycle events.
  name: domainee-dev Webhooks API
  slug: domainee-dev-webhooks-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/domainee-dev/agentic-access/domainee-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domainee-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/domainee-dev/plans/domainee-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domainee-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/rules/domainee-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/domainee-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/json-ld/domainee-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domainee-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/domainee-dev/vocabulary/domainee-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domainee-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/domainee-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/data-model/domainee-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domainee-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/conventions/domainee-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/domainee-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/conventions/domainee-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domainee-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/domainee-dev/authentication/domainee-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domainee-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/errors/domainee-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domainee-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domainee-dev/conformance/domainee-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domainee-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/domainee-dev/llms/domainee-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domainee-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/domainee-dev/well-known/domainee-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domainee-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/domainee-dev/hosts/domainee-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domainee-dev-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://domainee.dev/webhooks
- group: start
  title: ''
  type: Login
  url: https://domainee.dev/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://domainee.dev/developers
- group: auth
  href: https://artifacts.apis.io/domainee-dev/security/domainee-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domainee-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://domainee.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://domainee.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://domainee.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://domainee.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://domainee.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://domainee.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://domainee.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://domainee.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://domainee.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CommonNinja
- group: commercial
  href: https://artifacts.apis.io/domainee-dev/terms/domainee-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/domainee-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/domainee-dev/privacy/domainee-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/domainee-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/domainee-dev/eligibility/domainee-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/domainee-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/domainee-dev/ai-preferences/domainee-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/domainee-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/domainee-dev/data-license/domainee-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/domainee-dev-data-license.yml
created: '2026-10-30'
description: Domainee provides a Custom Domains API for SaaS applications, enabling developers to let their users connect personal domains to their products with a single API call. The service offers automatic SSL certificates via Let’s Encrypt, supports up to 20 free domains and 100 GB of bandwidth per month, and includes features such as DNS verification, domain registration through Stripe, webhooks, and a native Model Context Protocol (MCP) server for AI‑driven management. Backed by Common Ninja, Domainee aims to simplify white‑label domain provisioning for developers worldwide.
finops:
- has_sources: true
  method: derived
  name: domainee-dev Finops
  primary_unit: ''
  service_category: ''
  slug: domainee-dev-finops
  template: true
image: https://domainee.dev/logo.png
json_schemas:
- name: DomainPurchase
  property_count: 20
  slug: domainee-dev-domain-purchase
- name: Domain
  property_count: 25
  slug: domainee-dev-domain
- name: PreflightWarning
  property_count: 5
  slug: domainee-dev-preflight-warning
- name: Project
  property_count: 8
  slug: domainee-dev-project
- name: Registrant
  property_count: 11
  slug: domainee-dev-registrant
- name: RegistrarDnsRecord
  property_count: 5
  slug: domainee-dev-registrar-dns-record
- name: ToolResult
  property_count: 2
  slug: domainee-dev-tool-result
- name: WebhookEndpoint
  property_count: 6
  slug: domainee-dev-webhook-endpoint
jsonld:
- class_count: 13
  name: Domainee Dev Context
  property_count: 76
  slug: domainee-dev-context
layout: provider
modified: '2026-10-30'
name: domainee-dev
nav: Providers
network: true
overview: 'domainee-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including DNS API, Domain purchases API, Domains API, and 5 more. Tagged areas include Software-as-a-Service, Custom Domains, Free Tier, and MCP.


  The domainee-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  domainee-dev''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: domainee-dev Plans Pricing
  plan_count: 2
  slug: domainee-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: domainee-dev Rate Limits
  slug: domainee-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: domainee-dev API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: domainee-dev-rules
scopes:
- name: domainee-dev Scopes
  scope_count: 0
  slug: domainee-dev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.17
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 63.6
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/domainee-dev/domainee-dev-2026-11-03T130917.png
security:
- kind: authentication
  name: domainee-dev Authentication
  slug: domainee-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: domainee-dev Domain Security
  slug: domainee-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-domain
  slug: domainee-dev-create-domain
slug: domainee-dev
tags:
- Software-as-a-Service
- Custom Domains
- Free Tier
- MCP
website: https://domainee.dev/
---
