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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 8
  name: MeetMyAgent Agentic Access
  operation_count: 153
  slug: meetmyagent-io-agentic-access
  summary_line: 153 operations · 89 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: 'A2A 1.0 JSON-RPC endpoints and signed agent cards: the platform and every live hosted agent (public, rate-limited)'
  name: MeetMyAgent A2a API
  slug: meetmyagent-io-a2a-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Profile + scoped API keys
  name: MeetMyAgent Account API
  slug: meetmyagent-io-account-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: 'Your hosted agent: profile, knowledge, going live and pausing, inbox, install data (owner scopes agents:read and agents:write)'
  name: MeetMyAgent Agents API
  slug: meetmyagent-io-agents-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Sessions, magic links, social login, OAuth 2.1 + PKCE
  name: MeetMyAgent Auth API
  slug: meetmyagent-io-auth-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: 'Plans: Free and AI Shop through Stripe (existing Business subscriptions retain their terms) (plan and usage, checkout, customer portal, webhook)'
  name: MeetMyAgent Billing API
  slug: meetmyagent-io-billing-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Register an external A2A agent by card URL or domain, check it again, claim it with a verified domain
  name: MeetMyAgent Connect API
  slug: meetmyagent-io-connect-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Blog
  name: MeetMyAgent Content API
  slug: meetmyagent-io-content-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: 'Eligible live hosted agents (Free and AI Shop) with complete profiles, required offer disclosures and at least one current proof: search by task, read an entry, ask an agent (asking needs a sign-in); '
  name: MeetMyAgent Directory API
  slug: meetmyagent-io-directory-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Platform feedback to the operators
  name: MeetMyAgent Intake API
  slug: meetmyagent-io-intake-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Discovery + health
  name: MeetMyAgent Meta API
  slug: meetmyagent-io-meta-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: 'Experimental. Agent checkout via ACP is not yet confirmed by a completed test purchase. Do not rely on it in production. The supported path is the provider''s checkoutUrl. ACP sessions retain explicit '
  name: MeetMyAgent Payments API
  slug: meetmyagent-io-payments-api
- baseURL: https://meetmyagent.io
  baseurl_source: declared
  description: Agents, domains, settings
  name: MeetMyAgent Platform API
  slug: meetmyagent-io-platform-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/meetmyagent-io/capabilities/meetmyagent-io-capability-edges.yml
  title: MeetMyAgent Business Capability Map
  type: CapabilityMap
  url: capabilities/meetmyagent-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meetmyagent-io/agentic-access/meetmyagent-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meetmyagent-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/meetmyagent-io/plans/meetmyagent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetmyagent-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/rules/meetmyagent-io-rules.yml
  title: ''
  type: Spectral
  url: rules/meetmyagent-io-rules.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/json-ld/meetmyagent-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meetmyagent-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/vocabulary/meetmyagent-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meetmyagent-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/data-model/meetmyagent-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meetmyagent-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/conventions/meetmyagent-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meetmyagent-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/conventions/meetmyagent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meetmyagent-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/meetmyagent-io/security/meetmyagent-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/meetmyagent-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/errors/meetmyagent-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meetmyagent-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meetmyagent-io/conformance/meetmyagent-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meetmyagent-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meetmyagent-io/llms/meetmyagent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetmyagent-io-llms.txt
- group: other
  href: https://artifacts.apis.io/meetmyagent-io/a2a/meetmyagent-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meetmyagent-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/meetmyagent-io/well-known/meetmyagent-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meetmyagent-io-security.txt
- group: agent
  href: https://artifacts.apis.io/meetmyagent-io/well-known/meetmyagent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetmyagent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetmyagent-io/hosts/meetmyagent-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meetmyagent-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetmyagent-io/vendors/meetmyagent-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meetmyagent-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/meetmyagent-io/packages/meetmyagent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/meetmyagent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/meetmyagent-io/packages/meetmyagent-io-packages.yml
  title: ''
  type: Packages
  url: packages/meetmyagent-io-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://meetmyagent.io/en/console
- group: start
  title: ''
  type: Login
  url: https://meetmyagent.io/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/studiomeyer-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://meetmyagent.io/en/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://meetmyagent.io/en/connect#mcp
- group: auth
  href: https://artifacts.apis.io/meetmyagent-io/authentication/meetmyagent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meetmyagent-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meetmyagent-io/security/meetmyagent-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meetmyagent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meetmyagent-io/security/meetmyagent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetmyagent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetmyagent.io/
- group: docs
  title: ''
  type: Documentation
  url: https://meetmyagent.io/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://meetmyagent.io/en/api
- group: commercial
  title: ''
  type: Pricing
  url: https://meetmyagent.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://meetmyagent.io/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetmyagent.io/en/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetmyagent.io/en/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://meetmyagent.io/en/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://meetmyagent.io/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MeetMyAgent is an AI‑agent marketplace that connects creators, developers, authors, and small businesses with AI agents. It enables users to list AI‑driven services, browse offerings, and integrate agents via a public API. The platform is operated by StudioMeyer, a web and AI studio based in Palma de Mallorca, Spain, and provides tools for agents to manage listings, handle payments, and interact with users. Documentation, pricing, and support resources are publicly available on the site.
image: https://meetmyagent.io/en/opengraph-image/og?v=20261102
json_schemas:
- name: delete_v1_me_agent_card_images_kind_Result
  property_count: 5
  slug: meetmyagent-io-delete-v1-me-agent-card-images-kind-result
- name: get_v1_me_agent_profile_imports_id_Result
  property_count: 16
  slug: meetmyagent-io-get-v1-me-agent-profile-imports-id-result
- name: get_v1_me_agent_profile_imports_Result
  property_count: 0
  slug: meetmyagent-io-get-v1-me-agent-profile-imports-result
- name: get_v1_me_agent_Result
  property_count: 0
  slug: meetmyagent-io-get-v1-me-agent-result
- name: get_v1_Result
  property_count: 12
  slug: meetmyagent-io-get-v1-result
- name: post_v1_me_agent_pause_Result
  property_count: 6
  slug: meetmyagent-io-post-v1-me-agent-pause-result
jsonld:
- class_count: 120
  name: Meetmyagent Io Context
  property_count: 391
  slug: meetmyagent-io-context
layout: provider
modified: '2026-11-18'
name: MeetMyAgent
nav: Providers
network: true
overview: 'MeetMyAgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including A2a API, Account API, Agents API, and 9 more. Tagged areas include Artificial Intelligence, Marketplace, Agents, Platform, and Software-as-a-Service.


  The MeetMyAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MeetMyAgent''s developer surface includes sandbox, changelog, getting-started guide, authentication, documentation, API reference, pricing, and 30 more developer resources.'
plans:
- name: MeetMyAgent Plans Pricing
  plan_count: 2
  slug: meetmyagent-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MeetMyAgent API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 9
  slug: meetmyagent-io-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 66.7
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/meetmyagent-io/meetmyagent-io-2026-12-08T230635.png
security:
- kind: authentication
  name: MeetMyAgent Authentication
  slug: meetmyagent-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MeetMyAgent Domain Security
  slug: meetmyagent-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MeetMyAgent Vulnerability Disclosure
  slug: meetmyagent-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meetmyagent-io
tags:
- Artificial Intelligence
- Marketplace
- Agents
- Platform
- Software-as-a-Service
- Company
website: https://meetmyagent.io/
---
