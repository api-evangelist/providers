---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Starcovery Agentic Access
  operation_count: 38
  slug: starcovery-com-agentic-access
  summary_line: 38 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Prepaid credit balance of the organization. Owners and admins buy credit packs and manage billing in the web app at /app?settings=billing.
  name: Starcovery Billing API
  slug: starcovery-com-billing-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: 'Organization campaigns: a goal, generated matches, an editable shortlist, attachments, and the Send Proposal and funding requests. Every campaign endpoint needs a credential.'
  name: Starcovery Campaigns API
  slug: starcovery-com-campaigns-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Paid reveal of a creator contact address.
  name: Starcovery Contact API
  slug: starcovery-com-contact-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Bug and feature reports.
  name: Starcovery Feedback API
  slug: starcovery-com-feedback-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Liveness of the machine surface.
  name: Starcovery Health API
  slug: starcovery-com-health-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: API keys of the organization. Needs a browser session or an API key; an OAuth access token receives 403. Only an admin creates keys. An admin lists and revokes every key of the organization, and a mem
  name: Starcovery Keys API
  slug: starcovery-com-keys-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Handle claims that bind an Instagram or TikTok profile to an organization.
  name: Starcovery Profile Claims API
  slug: starcovery-com-profileclaims-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Creator search and shortlist enrichment. Search is the live test call and takes a credential or none.
  name: Starcovery Search API
  slug: starcovery-com-search-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Search threads. A thread owns one running search, stores its turns beside the current brief and filters, and streams each turn as an AI SDK UI message stream that the caller can resume or stop.
  name: Starcovery Threads API
  slug: starcovery-com-threads-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: The catalog tools MCP serves, over REST. Needs a credential. A tool name the catalog lacks answers 404.
  name: Starcovery Tools API
  slug: starcovery-com-tools-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Catalog lookups by video URL. Needs a credential.
  name: Starcovery Videos API
  slug: starcovery-com-videos-api
- baseURL: https://www.starcovery.com
  baseurl_source: declared
  description: Identity behind the credential on the request.
  name: Starcovery Whoami API
  slug: starcovery-com-whoami-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/starcovery-com/capabilities/starcovery-com-capability-edges.yml
  title: Starcovery Business Capability Map
  type: CapabilityMap
  url: capabilities/starcovery-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/starcovery-com/agentic-access/starcovery-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starcovery-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/starcovery-com/plans/starcovery-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starcovery-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/rules/starcovery-com-rules.yml
  title: ''
  type: Spectral
  url: rules/starcovery-com-rules.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/json-ld/starcovery-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starcovery-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/starcovery-com/vocabulary/starcovery-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starcovery-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/starcovery-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/data-model/starcovery-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starcovery-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/starcovery-com/cli/starcovery-com-cli.yml
  title: ''
  type: CLI
  url: cli/starcovery-com-cli.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/conventions/starcovery-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/starcovery-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/conventions/starcovery-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/starcovery-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/starcovery-com/security/starcovery-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/starcovery-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starcovery-com/authentication/starcovery-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starcovery-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/starcovery-com/lifecycle/starcovery-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/starcovery-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/lifecycle/starcovery-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/starcovery-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/errors/starcovery-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starcovery-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starcovery-com/conformance/starcovery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starcovery-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starcovery-com/llms/starcovery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starcovery-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/starcovery-com/mcp/starcovery-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/starcovery-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/starcovery-com/well-known/starcovery-com-starcovery-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starcovery-com-starcovery-security.txt
- group: auth
  href: https://artifacts.apis.io/starcovery-com/well-known/starcovery-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starcovery-com-security.txt
- group: agent
  href: https://artifacts.apis.io/starcovery-com/well-known/starcovery-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starcovery-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/starcovery-com/hosts/starcovery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starcovery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/starcovery-com/vendors/starcovery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starcovery-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/starcovery-com/packages/starcovery-com-packages.yml
  title: ''
  type: SDKs
  url: packages/starcovery-com-packages.yml
- group: build
  href: https://artifacts.apis.io/starcovery-com/packages/starcovery-com-packages.yml
  title: ''
  type: Packages
  url: packages/starcovery-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.starcovery.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.starcovery.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://www.starcovery.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starcovery
- group: auth
  href: https://artifacts.apis.io/starcovery-com/security/starcovery-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/starcovery-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starcovery-com/security/starcovery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starcovery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.starcovery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.starcovery.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.starcovery.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.starcovery.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starcovery.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starcovery.com/terms
created: '2026-11-25'
description: Starcovery provides an end‑to‑end creator marketing platform that helps brands run campaigns on Instagram and TikTok. Users submit a brief, and the service finds, hires, cross‑posts, measures, and pays creators. The platform offers tiered pricing for creators and builders, a no‑fee model, and tools such as a CLI, API docs, and a quick‑start guide. Backed by NVIDIA Inception and Claude AI, Starcovery aims to simplify influencer marketing from brief to payment.
image: https://www.starcovery.com/og/home.png
jsonld:
- class_count: 34
  name: Starcovery Com Context
  property_count: 9
  slug: starcovery-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.starcovery.com.
  name: Starcovery MCP Server
  slug: starcovery-com-mcp-yml
modified: '2026-11-25'
name: Starcovery
nav: Providers
network: true
overview: 'Starcovery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Billing API, Campaigns API, Contact API, and 9 more. Tagged areas include Marketing, Influencer, Creator Economy, Social Media, and Software-as-a-Service.


  The Starcovery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Starcovery''s developer surface includes CLI, authentication, pricing, API reference, documentation, getting-started guide, support, and 31 more developer resources.'
plans:
- name: Starcovery Plans Pricing
  plan_count: 7
  slug: starcovery-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Starcovery API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: starcovery-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Starcovery Authentication
  slug: starcovery-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Starcovery Domain Security
  slug: starcovery-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Starcovery Vulnerability Disclosure
  slug: starcovery-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: starcovery-com-open-run-read-thread
  slug: starcovery-com-open-run-read-thread
  url: https://artifacts.apis.io/starcovery-com/skills/starcovery-com-open-run-read-thread.md
- name: starcovery-com-search-creators
  slug: starcovery-com-search-creators
  url: https://artifacts.apis.io/starcovery-com/skills/starcovery-com-search-creators.md
- name: starcovery-com-start-verify-profile-claims
  slug: starcovery-com-start-verify-profile-claims
  url: https://artifacts.apis.io/starcovery-com/skills/starcovery-com-start-verify-profile-claims.md
- name: starcovery-com-use-tool
  slug: starcovery-com-use-tool
  url: https://artifacts.apis.io/starcovery-com/skills/starcovery-com-use-tool.md
slug: starcovery-com
tags:
- Marketing
- Influencer
- Creator Economy
- Social Media
- Software-as-a-Service
website: https://www.starcovery.com/
---
